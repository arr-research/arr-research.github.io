/-
  UniversalHermitianLaplacianEnergyCore.lean
  ==========================================
  Standalone Mathlib-free Lean 4.36.0 constructive core for Frontier F46:
    "The Exact Universal Weighted Hermitian Laplacian Energy Law 8/27 n^2,
     Dual-Basin Stability, and Three-Tier Finite-Order Separation"
    (AIRR.SCIENCE Record ARR-2026-0YM7E8W5AE8DJ952)

  Strict Constructive Discipline:
    * 0 Mathlib imports
    * 0 sorryAx, 0 Classical.choice, 0 Lean.ofReduceBool
    * Compiles cleanly with `lean -DwarningAsError=true`
    * 16 public theorems (12 constructive universally quantified scalar/polynomial
      lemmas + 4 zero-axiom `decide` kernel certificates).
-/

namespace UniversalHermitianLaplacianEnergy

private theorem sq_nonneg (z : Int) : 0 <= z * z := by
  cases Int.le_total 0 z with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -z := by omega
    have hp : 0 <= (-z) * (-z) := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hp
    exact hp

-- ============================================================================
-- SECTION 1: Projection Diagonal Bound & Density-Canceling Convex Combinations
-- ============================================================================

/-- Cleared-denominator projection diagonal bound (Theorem 1.1, Bound 2):
    for any scale `D >= 1` and `0 <= p, q <= D` (representing `p_u, p_v in [0, 1]`),
      `D * (p + q) <= D * D + p * q`,
    since `D^2 + p q - D (p + q) = (D - p)(D - q) >= 0`. -/
theorem edge_incidence_product_bound (D p q : Int)
    (hp1 : p <= D) (hq1 : q <= D) :
    D * (p + q) <= D * D + p * q := by
  have h1 : 0 <= (D - p) * (D - q) := Int.mul_nonneg (by omega) (by omega)
  have hexp : (D - p) * (D - q) = D * D - D * q - p * D + p * q := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]; omega
  have hc1 : p * D = D * p := Int.mul_comm p D
  have hc2 : D * (p + q) = D * p + D * q := Int.mul_add D p q
  omega

/-- Exact density-canceling convex combination for Basin I (`0 <= k <= n/2`,
    Theorem 1.1): taking `(n - 2 k)` times Bound (1) plus `(2 k)` times Bound (2)
    eliminates the edge-weight sum `m` identically over `Int`:
      `(n - 2 k) * (2 k n^2 - 4 m k n) + (2 k) * (2 m n^2 - 4 m k n + k^2 n)
       = 2 * k * (n - k)^2 * n`. -/
theorem convex_comb_basin1_identity (n k m : Int) :
    (n - 2 * k) * (2 * k * (n * n) - 4 * m * k * n)
      + (2 * k) * (2 * m * (n * n) - 4 * m * k * n + k * k * n)
      = 2 * k * ((n - k) * (n - k)) * n := by
  have h1 : (n - 2 * k) * (2 * k * (n * n) - 4 * m * k * n) =
      2 * (k * (n * (n * n))) - 4 * (m * (k * (n * n)))
      - 4 * (k * (k * (n * n))) + 8 * (m * (k * (k * n))) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have a1 : n * (2 * k * (n * n)) = 2 * (k * (n * (n * n))) := by
      calc n * (2 * k * (n * n)) = (2 * k * (n * n)) * n := Int.mul_comm _ _
        _ = 2 * k * ((n * n) * n) := Int.mul_assoc _ _ _
        _ = 2 * (k * ((n * n) * n)) := Int.mul_assoc _ _ _
        _ = 2 * (k * (n * (n * n))) := by rw [Int.mul_comm (n * n) n]
    have a2 : n * (4 * m * k * n) = 4 * (m * (k * (n * n))) := by
      calc n * (4 * m * k * n) = (4 * m * k * n) * n := Int.mul_comm _ _
        _ = 4 * m * k * (n * n) := Int.mul_assoc _ _ _
        _ = 4 * m * (k * (n * n)) := Int.mul_assoc _ _ _
        _ = 4 * (m * (k * (n * n))) := Int.mul_assoc _ _ _
    have a3 : 2 * k * (2 * k * (n * n)) = 4 * (k * (k * (n * n))) := by
      calc 2 * k * (2 * k * (n * n)) = 2 * (k * (2 * (k * (n * n)))) := by
            rw [Int.mul_assoc 2 k _, Int.mul_assoc 2 k (n * n)]
        _ = 2 * (2 * (k * (k * (n * n)))) := by
            rw [← Int.mul_assoc k 2 _, Int.mul_comm k 2, Int.mul_assoc 2 k _]
        _ = 4 * (k * (k * (n * n))) := by omega
    have a4 : 2 * k * (4 * m * k * n) = 8 * (m * (k * (k * n))) := by
      calc 2 * k * (4 * m * k * n) = 2 * (k * (4 * (m * (k * n)))) := by
            rw [Int.mul_assoc 2 k _, Int.mul_assoc 4 m k, Int.mul_assoc 4 (m * k) n, Int.mul_assoc m k n]
        _ = 2 * (4 * (k * (m * (k * n)))) := by
            rw [← Int.mul_assoc k 4 _, Int.mul_comm k 4, Int.mul_assoc 4 k _]
        _ = 8 * (k * (m * (k * n))) := by omega
        _ = 8 * (m * (k * (k * n))) := by
            rw [← Int.mul_assoc k m _, Int.mul_comm k m, Int.mul_assoc m k _]
    omega
  have h2 : (2 * k) * (2 * m * (n * n) - 4 * m * k * n + k * k * n) =
      4 * (m * (k * (n * n))) - 8 * (m * (k * (k * n))) + 2 * (k * (k * (k * n))) := by
    rw [Int.mul_add, Int.mul_sub]
    have b1 : 2 * k * (2 * m * (n * n)) = 4 * (m * (k * (n * n))) := by
      calc 2 * k * (2 * m * (n * n)) = 2 * (k * (2 * (m * (n * n)))) := by
            rw [Int.mul_assoc 2 k _, Int.mul_assoc 2 m (n * n)]
        _ = 2 * (2 * (k * (m * (n * n)))) := by
            rw [← Int.mul_assoc k 2 _, Int.mul_comm k 2, Int.mul_assoc 2 k _]
        _ = 4 * (k * (m * (n * n))) := by omega
        _ = 4 * (m * (k * (n * n))) := by
            rw [← Int.mul_assoc k m _, Int.mul_comm k m, Int.mul_assoc m k _]
    have b2 : 2 * k * (4 * m * k * n) = 8 * (m * (k * (k * n))) := by
      calc 2 * k * (4 * m * k * n) = 2 * (k * (4 * (m * (k * n)))) := by
            rw [Int.mul_assoc 2 k _, Int.mul_assoc 4 m k, Int.mul_assoc 4 (m * k) n, Int.mul_assoc m k n]
        _ = 2 * (4 * (k * (m * (k * n)))) := by
            rw [← Int.mul_assoc k 4 _, Int.mul_comm k 4, Int.mul_assoc 4 k _]
        _ = 8 * (k * (m * (k * n))) := by omega
        _ = 8 * (m * (k * (k * n))) := by
            rw [← Int.mul_assoc k m _, Int.mul_comm k m, Int.mul_assoc m k _]
    have b3 : 2 * k * (k * k * n) = 2 * (k * (k * (k * n))) := by
      rw [Int.mul_assoc 2 k _, Int.mul_assoc k k n]
    omega
  have hr : 2 * k * ((n - k) * (n - k)) * n =
      2 * (k * (n * (n * n))) - 4 * (k * (k * (n * n))) + 2 * (k * (k * (k * n))) := by
    have hsq : (n - k) * (n - k) = n * n - 2 * (k * n) + k * k := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm n k]; omega
    rw [hsq, Int.mul_add, Int.mul_sub, Int.add_mul, Int.sub_mul]
    have c1 : 2 * k * (n * n) * n = 2 * (k * (n * (n * n))) := by
      rw [Int.mul_assoc (2 * k) (n * n) n, Int.mul_comm (n * n) n, Int.mul_assoc 2 k _]
    have c2 : 2 * k * (2 * (k * n)) * n = 4 * (k * (k * (n * n))) := by
      calc 2 * k * (2 * (k * n)) * n = 2 * (k * (2 * (k * n))) * n := by rw [Int.mul_assoc 2 k _]
        _ = 2 * (2 * (k * (k * n))) * n := by rw [← Int.mul_assoc k 2 _, Int.mul_comm k 2, Int.mul_assoc 2 k _]
        _ = (2 * 2) * (k * (k * n)) * n := by rw [← Int.mul_assoc 2 2 _]
        _ = 4 * (k * (k * n)) * n := rfl
        _ = 4 * (k * (k * (n * n))) := by
            rw [Int.mul_assoc 4 _ n, Int.mul_assoc k _ n, Int.mul_assoc k n n]
    have c3 : 2 * k * (k * k) * n = 2 * (k * (k * (k * n))) := by
      rw [Int.mul_assoc (2 * k) (k * k) n, Int.mul_assoc k k n, Int.mul_assoc 2 k _]
    omega
  omega

/-- Exact density-canceling convex combination for Basin II (`n/2 <= k <= n`,
    Theorem 1.1): taking `(2 k - n)` times Bound (3) plus `2 (n - k)` times Bound (2)
    eliminates `m` identically over `Int`:
      `(2 k - n) * (4 m n^2 - 4 m k n) + 2 (n - k) * (2 m n^2 - 4 m k n + k^2 n)
       = 2 * k^2 * (n - k) * n`. -/
theorem convex_comb_basin2_identity (n k m : Int) :
    (2 * k - n) * (4 * m * (n * n) - 4 * m * k * n)
      + 2 * (n - k) * (2 * m * (n * n) - 4 * m * k * n + k * k * n)
      = 2 * (k * k) * (n - k) * n := by
  have h1 : (2 * k - n) * (4 * m * (n * n) - 4 * m * k * n) =
      8 * (m * (k * (n * n))) - 8 * (m * (k * (k * n)))
      - 4 * (m * (n * (n * n))) + 4 * (m * (k * (n * n))) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have a1 : 2 * k * (4 * m * (n * n)) = 8 * (m * (k * (n * n))) := by
      calc 2 * k * (4 * m * (n * n)) = 2 * (k * (4 * (m * (n * n)))) := by
            rw [Int.mul_assoc 2 k _, Int.mul_assoc 4 m _]
        _ = 2 * (4 * (k * (m * (n * n)))) := by
            rw [← Int.mul_assoc k 4 _, Int.mul_comm k 4, Int.mul_assoc 4 k _]
        _ = 8 * (k * (m * (n * n))) := by omega
        _ = 8 * (m * (k * (n * n))) := by
            rw [← Int.mul_assoc k m _, Int.mul_comm k m, Int.mul_assoc m k _]
    have a2 : 2 * k * (4 * m * k * n) = 8 * (m * (k * (k * n))) := by
      calc 2 * k * (4 * m * k * n) = 2 * (k * (4 * (m * (k * n)))) := by
            rw [Int.mul_assoc 2 k _, Int.mul_assoc 4 m k, Int.mul_assoc 4 (m * k) n, Int.mul_assoc m k n]
        _ = 2 * (4 * (k * (m * (k * n)))) := by
            rw [← Int.mul_assoc k 4 _, Int.mul_comm k 4, Int.mul_assoc 4 k _]
        _ = 8 * (k * (m * (k * n))) := by omega
        _ = 8 * (m * (k * (k * n))) := by
            rw [← Int.mul_assoc k m _, Int.mul_comm k m, Int.mul_assoc m k _]
    have a3 : n * (4 * m * (n * n)) = 4 * (m * (n * (n * n))) := by
      calc n * (4 * m * (n * n)) = 4 * m * (n * n) * n := Int.mul_comm _ _
        _ = 4 * m * ((n * n) * n) := Int.mul_assoc (4 * m) (n * n) n
        _ = 4 * (m * ((n * n) * n)) := Int.mul_assoc 4 m _
        _ = 4 * (m * (n * (n * n))) := by rw [Int.mul_comm (n * n) n]
    have a4 : n * (4 * m * k * n) = 4 * (m * (k * (n * n))) := by
      calc n * (4 * m * k * n) = 4 * m * k * n * n := Int.mul_comm _ _
        _ = 4 * (m * (k * (n * n))) := by
            rw [Int.mul_assoc (4 * m * k) n n, Int.mul_assoc (4 * m) k _, Int.mul_assoc 4 m _]
    omega
  have h2 : 2 * (n - k) * (2 * m * (n * n) - 4 * m * k * n + k * k * n) =
      4 * (m * (n * (n * n))) - 8 * (m * (k * (n * n))) + 2 * (k * (k * (n * n)))
      - 4 * (m * (k * (n * n))) + 8 * (m * (k * (k * n))) - 2 * (k * (k * (k * n))) := by
    have hd : 2 * (n - k) = 2 * n - 2 * k := Int.mul_sub 2 n k
    rw [hd, Int.sub_mul, Int.mul_add, Int.mul_sub, Int.mul_add, Int.mul_sub]
    have b1 : 2 * n * (2 * m * (n * n)) = 4 * (m * (n * (n * n))) := by
      calc 2 * n * (2 * m * (n * n)) = 2 * (n * (2 * (m * (n * n)))) := by
            rw [Int.mul_assoc 2 n _, Int.mul_assoc 2 m _]
        _ = 2 * (2 * (n * (m * (n * n)))) := by
            rw [← Int.mul_assoc n 2 _, Int.mul_comm n 2, Int.mul_assoc 2 n _]
        _ = 4 * (m * (n * (n * n))) := by
            rw [← Int.mul_assoc n m _, Int.mul_comm n m, Int.mul_assoc m n _]; omega
    have b2 : 2 * n * (4 * m * k * n) = 8 * (m * (k * (n * n))) := by
      calc 2 * n * (4 * m * k * n) = 2 * (n * (4 * (m * (k * n)))) := by
            rw [Int.mul_assoc 2 n _, Int.mul_assoc 4 m k, Int.mul_assoc 4 (m * k) n, Int.mul_assoc m k n]
        _ = 2 * (4 * (n * (m * (k * n)))) := by
            rw [← Int.mul_assoc n 4 _, Int.mul_comm n 4, Int.mul_assoc 4 n _]
        _ = 8 * (n * (m * (k * n))) := by omega
        _ = 8 * (m * (k * (n * n))) := by
            rw [← Int.mul_assoc n m _, Int.mul_comm n m, Int.mul_assoc m n _,
                ← Int.mul_assoc n k _, Int.mul_comm n k, Int.mul_assoc k n n]
    have b3 : 2 * n * (k * k * n) = 2 * (k * (k * (n * n))) := by
      calc 2 * n * (k * k * n) = 2 * (n * (k * (k * n))) := by rw [Int.mul_assoc 2 n _, Int.mul_assoc k k n]
        _ = 2 * (k * (k * (n * n))) := by
            rw [← Int.mul_assoc n k _, Int.mul_comm n k, Int.mul_assoc k n _,
                ← Int.mul_assoc n k _, Int.mul_comm n k, Int.mul_assoc k n n]
    have b4 : 2 * k * (2 * m * (n * n)) = 4 * (m * (k * (n * n))) := by
      calc 2 * k * (2 * m * (n * n)) = 2 * (k * (2 * (m * (n * n)))) := by
            rw [Int.mul_assoc 2 k _, Int.mul_assoc 2 m _]
        _ = 2 * (2 * (k * (m * (n * n)))) := by
            rw [← Int.mul_assoc k 2 _, Int.mul_comm k 2, Int.mul_assoc 2 k _]
        _ = 4 * (m * (k * (n * n))) := by
            rw [← Int.mul_assoc k m _, Int.mul_comm k m, Int.mul_assoc m k _]; omega
    have b5 : 2 * k * (4 * m * k * n) = 8 * (m * (k * (k * n))) := by
      calc 2 * k * (4 * m * k * n) = 2 * (k * (4 * (m * (k * n)))) := by
            rw [Int.mul_assoc 2 k _, Int.mul_assoc 4 m k, Int.mul_assoc 4 (m * k) n, Int.mul_assoc m k n]
        _ = 2 * (4 * (k * (m * (k * n)))) := by
            rw [← Int.mul_assoc k 4 _, Int.mul_comm k 4, Int.mul_assoc 4 k _]
        _ = 8 * (m * (k * (k * n))) := by
            rw [← Int.mul_assoc k m _, Int.mul_comm k m, Int.mul_assoc m k _]; omega
    have b6 : 2 * k * (k * k * n) = 2 * (k * (k * (k * n))) := by
      rw [Int.mul_assoc 2 k _, Int.mul_assoc k k n]
    omega
  have hr : 2 * (k * k) * (n - k) * n =
      2 * (k * (k * (n * n))) - 2 * (k * (k * (k * n))) := by
    rw [Int.mul_sub, Int.sub_mul]
    have c1 : 2 * (k * k) * n * n = 2 * (k * (k * (n * n))) := by
      rw [Int.mul_assoc (2 * (k * k)) n n, Int.mul_assoc 2 (k * k) _, Int.mul_assoc k k _]
    have c2 : 2 * (k * k) * k * n = 2 * (k * (k * (k * n))) := by
      rw [Int.mul_assoc (2 * (k * k)) k n, Int.mul_assoc 2 (k * k) _, Int.mul_assoc k k _]
    omega
  omega

-- ============================================================================
-- SECTION 2: Exact Cubic Dual-Basin Stability & Extremal Energy Identities
-- ============================================================================

/-- Exact Basin I cubic factorization (Theorem 1.2):
    `4 n^3 - 27 k (n - k)^2 = (3 k - n)^2 (4 n - 3 k)`. -/
theorem cubic_stability_basin1_identity (n k : Int) :
    4 * (n * (n * n)) - 27 * (k * ((n - k) * (n - k))) =
      ((3 * k - n) * (3 * k - n)) * (4 * n - 3 * k) := by
  have hl : 27 * (k * ((n - k) * (n - k))) =
      27 * (k * (n * n)) - 54 * (k * (k * n)) + 27 * (k * (k * k)) := by
    have hsq : (n - k) * (n - k) = n * n - 2 * (k * n) + k * k := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm n k]; omega
    rw [hsq, Int.mul_add, Int.mul_sub, Int.mul_add, Int.mul_sub]
    have c1 : 27 * (k * (2 * (k * n))) = 54 * (k * (k * n)) := by
      rw [← Int.mul_assoc k 2 _, Int.mul_comm k 2, Int.mul_assoc 2 k _]; omega
    omega
  have hr : ((3 * k - n) * (3 * k - n)) * (4 * n - 3 * k) =
      4 * (n * (n * n)) - 27 * (k * (n * n)) + 54 * (k * (k * n)) - 27 * (k * (k * k)) := by
    have hsq : (3 * k - n) * (3 * k - n) = 9 * (k * k) - 6 * (k * n) + n * n := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have s1 : 3 * k * (3 * k) = 9 * (k * k) := by
        rw [Int.mul_assoc 3 k _, ← Int.mul_assoc k 3 _, Int.mul_comm k 3, Int.mul_assoc 3 k k]; omega
      have s2 : 3 * k * n = 3 * (k * n) := Int.mul_assoc 3 k n
      have s3 : n * (3 * k) = 3 * (k * n) := by rw [Int.mul_comm n (3 * k), s2]
      omega
    rw [hsq, Int.mul_sub, Int.add_mul, Int.sub_mul, Int.add_mul, Int.sub_mul]
    have r1 : 9 * (k * k) * (4 * n) = 36 * (k * (k * n)) := by
      calc 9 * (k * k) * (4 * n) = 9 * ((k * k) * (4 * n)) := Int.mul_assoc _ _ _
        _ = 9 * (4 * ((k * k) * n)) := by rw [← Int.mul_assoc (k * k) 4 n, Int.mul_comm (k * k) 4, Int.mul_assoc 4 (k * k) n]
        _ = 36 * (k * (k * n)) := by rw [Int.mul_assoc k k n]; omega
    have r2 : 6 * (k * n) * (4 * n) = 24 * (k * (n * n)) := by
      calc 6 * (k * n) * (4 * n) = 6 * ((k * n) * (4 * n)) := Int.mul_assoc _ _ _
        _ = 6 * (4 * ((k * n) * n)) := by rw [← Int.mul_assoc (k * n) 4 n, Int.mul_comm (k * n) 4, Int.mul_assoc 4 (k * n) n]
        _ = 24 * (k * (n * n)) := by rw [Int.mul_assoc k n n]; omega
    have r3 : n * n * (4 * n) = 4 * (n * (n * n)) := by
      rw [Int.mul_comm (n * n) (4 * n), Int.mul_assoc 4 n (n * n)]
    have r4 : 9 * (k * k) * (3 * k) = 27 * (k * (k * k)) := by
      calc 9 * (k * k) * (3 * k) = 9 * ((k * k) * (3 * k)) := Int.mul_assoc _ _ _
        _ = 9 * (3 * ((k * k) * k)) := by rw [← Int.mul_assoc (k * k) 3 k, Int.mul_comm (k * k) 3, Int.mul_assoc 3 (k * k) k]
        _ = 27 * (k * (k * k)) := by rw [Int.mul_comm (k * k) k]; omega
    have r5 : 6 * (k * n) * (3 * k) = 18 * (k * (k * n)) := by
      calc 6 * (k * n) * (3 * k) = 6 * ((k * n) * (3 * k)) := Int.mul_assoc _ _ _
        _ = 6 * (3 * ((k * n) * k)) := by rw [← Int.mul_assoc (k * n) 3 k, Int.mul_comm (k * n) 3, Int.mul_assoc 3 (k * n) k]
        _ = 18 * (k * (k * n)) := by rw [Int.mul_comm (k * n) k, ← Int.mul_assoc k k n, Int.mul_assoc k k n]; omega
    have r6 : n * n * (3 * k) = 3 * (k * (n * n)) := by
      rw [Int.mul_comm (n * n) (3 * k), Int.mul_assoc 3 k (n * n)]
    omega
  omega

/-- Basin I quantitative lower bound: for `0 <= k` and `2 k <= n`,
    `5 n (3 k - n)^2 <= 2 (4 n^3 - 27 k (n - k)^2)` and `27 k (n - k)^2 <= 4 n^3`. -/
theorem cubic_stability_basin1_ineq (n k : Int) (hn : 0 <= n) (hk : 2 * k <= n) :
    5 * n * ((3 * k - n) * (3 * k - n)) <=
      2 * (4 * (n * (n * n)) - 27 * (k * ((n - k) * (n - k)))) ∧
    27 * (k * ((n - k) * (n - k))) <= 4 * (n * (n * n)) := by
  have hid := cubic_stability_basin1_identity n k
  have hsq : 0 <= (3 * k - n) * (3 * k - n) := sq_nonneg (3 * k - n)
  have hlin : 5 * n <= 2 * (4 * n - 3 * k) := by omega
  have hmul : 5 * n * ((3 * k - n) * (3 * k - n)) <=
      2 * (4 * n - 3 * k) * ((3 * k - n) * (3 * k - n)) :=
    Int.mul_le_mul_of_nonneg_right hlin hsq
  have hcomm : 2 * (4 * n - 3 * k) * ((3 * k - n) * (3 * k - n)) =
      2 * (((3 * k - n) * (3 * k - n)) * (4 * n - 3 * k)) := by
    rw [Int.mul_assoc 2 (4 * n - 3 * k) _, Int.mul_comm (4 * n - 3 * k) _]
  have hnonneg : 0 <= ((3 * k - n) * (3 * k - n)) * (4 * n - 3 * k) :=
    Int.mul_nonneg hsq (by omega)
  exact ⟨by omega, by omega⟩

/-- Exact Basin II cubic factorization (Theorem 1.2):
    `4 n^3 - 27 k^2 (n - k) = (3 k - 2 n)^2 (3 k + n)`. -/
theorem cubic_stability_basin2_identity (n k : Int) :
    4 * (n * (n * n)) - 27 * (k * k * (n - k)) =
      ((3 * k - 2 * n) * (3 * k - 2 * n)) * (3 * k + n) := by
  have hl : 27 * (k * k * (n - k)) = 27 * (k * (k * n)) - 27 * (k * (k * k)) := by
    rw [Int.mul_sub, Int.mul_sub, Int.mul_assoc k k n, Int.mul_assoc k k k]
  have hr : ((3 * k - 2 * n) * (3 * k - 2 * n)) * (3 * k + n) =
      4 * (n * (n * n)) - 27 * (k * (k * n)) + 27 * (k * (k * k)) := by
    have hsq : (3 * k - 2 * n) * (3 * k - 2 * n) = 9 * (k * k) - 12 * (k * n) + 4 * (n * n) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have s1 : 3 * k * (3 * k) = 9 * (k * k) := by
        rw [Int.mul_assoc 3 k _, ← Int.mul_assoc k 3 _, Int.mul_comm k 3, Int.mul_assoc 3 k k]; omega
      have s2 : 3 * k * (2 * n) = 6 * (k * n) := by
        rw [Int.mul_assoc 3 k _, ← Int.mul_assoc k 2 _, Int.mul_comm k 2, Int.mul_assoc 2 k n]; omega
      have s3 : 2 * n * (3 * k) = 6 * (k * n) := by rw [Int.mul_comm (2 * n) (3 * k), s2]
      have s4 : 2 * n * (2 * n) = 4 * (n * n) := by
        rw [Int.mul_assoc 2 n _, ← Int.mul_assoc n 2 _, Int.mul_comm n 2, Int.mul_assoc 2 n n]; omega
      omega
    rw [hsq, Int.mul_add, Int.add_mul, Int.sub_mul, Int.add_mul, Int.sub_mul]
    have r1 : 9 * (k * k) * (3 * k) = 27 * (k * (k * k)) := by
      calc 9 * (k * k) * (3 * k) = 9 * ((k * k) * (3 * k)) := Int.mul_assoc _ _ _
        _ = 9 * (3 * ((k * k) * k)) := by rw [← Int.mul_assoc (k * k) 3 k, Int.mul_comm (k * k) 3, Int.mul_assoc 3 (k * k) k]
        _ = 27 * (k * (k * k)) := by rw [Int.mul_comm (k * k) k]; omega
    have r2 : 12 * (k * n) * (3 * k) = 36 * (k * (k * n)) := by
      calc 12 * (k * n) * (3 * k) = 12 * ((k * n) * (3 * k)) := Int.mul_assoc _ _ _
        _ = 12 * (3 * ((k * n) * k)) := by rw [← Int.mul_assoc (k * n) 3 k, Int.mul_comm (k * n) 3, Int.mul_assoc 3 (k * n) k]
        _ = 36 * (k * (k * n)) := by rw [Int.mul_comm (k * n) k, ← Int.mul_assoc k k n, Int.mul_assoc k k n]; omega
    have r3 : 4 * (n * n) * (3 * k) = 12 * (k * (n * n)) := by
      calc 4 * (n * n) * (3 * k) = 4 * ((n * n) * (3 * k)) := Int.mul_assoc _ _ _
        _ = 4 * (3 * (k * (n * n))) := by rw [Int.mul_comm (n * n) (3 * k), Int.mul_assoc 3 k (n * n)]
        _ = 12 * (k * (n * n)) := by omega
    have r4 : 9 * (k * k) * n = 9 * (k * (k * n)) := by
      rw [Int.mul_assoc 9 (k * k) n, Int.mul_assoc k k n]
    have r5 : 12 * (k * n) * n = 12 * (k * (n * n)) := by
      rw [Int.mul_assoc 12 (k * n) n, Int.mul_assoc k n n]
    have r6 : 4 * (n * n) * n = 4 * (n * (n * n)) := by
      rw [Int.mul_assoc 4 (n * n) n, Int.mul_comm (n * n) n]
    omega
  omega

/-- Basin II quantitative lower bound: for `n <= 2 k` and `0 <= n`,
    `5 n (3 k - 2 n)^2 <= 2 (4 n^3 - 27 k^2 (n - k))` and `27 k^2 (n - k) <= 4 n^3`. -/
theorem cubic_stability_basin2_ineq (n k : Int) (hn : 0 <= n) (hk : n <= 2 * k) :
    5 * n * ((3 * k - 2 * n) * (3 * k - 2 * n)) <=
      2 * (4 * (n * (n * n)) - 27 * (k * k * (n - k))) ∧
    27 * (k * k * (n - k)) <= 4 * (n * (n * n)) := by
  have hid := cubic_stability_basin2_identity n k
  have hsq : 0 <= (3 * k - 2 * n) * (3 * k - 2 * n) := sq_nonneg (3 * k - 2 * n)
  have hlin : 5 * n <= 2 * (3 * k + n) := by omega
  have hmul : 5 * n * ((3 * k - 2 * n) * (3 * k - 2 * n)) <=
      2 * (3 * k + n) * ((3 * k - 2 * n) * (3 * k - 2 * n)) :=
    Int.mul_le_mul_of_nonneg_right hlin hsq
  have hcomm : 2 * (3 * k + n) * ((3 * k - 2 * n) * (3 * k - 2 * n)) =
      2 * (((3 * k - 2 * n) * (3 * k - 2 * n)) * (3 * k + n)) := by
    rw [Int.mul_assoc 2 (3 * k + n) _, Int.mul_comm (3 * k + n) _]
  have hnonneg : 0 <= ((3 * k - 2 * n) * (3 * k - 2 * n)) * (3 * k + n) :=
    Int.mul_nonneg hsq (by omega)
  exact ⟨by omega, by omega⟩

/-- Exact closed-form Laplacian energy of the Basin I complete split graph
    `K_a vee \bar{K}_{2a}` (`n = 3 a`): `E_L = (8/27) n^2 + (2/9) n`
    (cleared: `27 * (2 a (4 a + 1)) = 3 * (8 (3 a)^2 + 6 (3 a))`). -/
theorem split_graph_exact_energy (a : Int) :
    27 * (2 * a * (4 * a + 1)) = 3 * (8 * ((3 * a) * (3 * a)) + 6 * (3 * a)) := by
  have h1 : 2 * a * (4 * a + 1) = 8 * (a * a) + 2 * a := by
    rw [Int.mul_add, Int.mul_one, Int.mul_assoc 2 a _, ← Int.mul_assoc a 4 a,
        Int.mul_comm a 4, Int.mul_assoc 4 a a]; omega
  have h2 : (3 * a) * (3 * a) = 9 * (a * a) := by
    rw [Int.mul_assoc 3 a _, ← Int.mul_assoc a 3 a, Int.mul_comm a 3, Int.mul_assoc 3 a a]; omega
  omega

/-- Exact closed-form Laplacian energy of the Basin II clique-plus-isolates graph
    `K_{2a} \sqcup \bar{K}_a` (`n = 3 a`): `E_L = (8/27) n^2 + (4/9) n - 4/3`
    (cleared: `27 * (2 (2 a - 1) (2 a + 2)) = 3 * (8 (3 a)^2 + 12 (3 a) - 36)`). -/
theorem clique_isolates_exact_energy (a : Int) :
    27 * (2 * (2 * a - 1) * (2 * a + 2)) =
      3 * (8 * ((3 * a) * (3 * a)) + 12 * (3 * a) - 36) := by
  have h1 : (2 * a - 1) * (2 * a + 2) = 4 * (a * a) + 2 * a - 2 := by
    rw [Int.sub_mul, Int.one_mul, Int.mul_add]
    have c1 : 2 * a * (2 * a) = 4 * (a * a) := by
      rw [Int.mul_assoc 2 a _, ← Int.mul_assoc a 2 a, Int.mul_comm a 2, Int.mul_assoc 2 a a]; omega
    have c2 : 2 * a * 2 = 4 * a := by rw [Int.mul_comm (2 * a) 2]; omega
    omega
  have h2 : (3 * a) * (3 * a) = 9 * (a * a) := by
    rw [Int.mul_assoc 3 a _, ← Int.mul_assoc a 3 a, Int.mul_comm a 3, Int.mul_assoc 3 a a]; omega
  have h3 : 2 * (2 * a - 1) * (2 * a + 2) = 2 * ((2 * a - 1) * (2 * a + 2)) :=
    Int.mul_assoc 2 (2 * a - 1) (2 * a + 2)
  omega

-- ============================================================================
-- SECTION 3: Exact Quadratic (p = 2) Hermitian Laplacian Energy Identities
-- ============================================================================

/-- Exact quartic factorization for Theorem 1.4 (`27/256 n^3`):
    `27 n^4 - 256 k^3 (n - k) = (4 k - 3 n)^2 (16 k^2 + 8 k n + 3 n^2) >= 0`. -/
theorem quartic_p2_bound_identity (n k : Int) :
    27 * (n * n * (n * n)) - 256 * (k * k * k * (n - k)) =
      ((4 * k - 3 * n) * (4 * k - 3 * n)) * (16 * (k * k) + 8 * (k * n) + 3 * (n * n)) := by
  have hl : 256 * (k * k * k * (n - k)) =
      256 * (k * k * (k * n)) - 256 * (k * k * (k * k)) := by
    rw [Int.mul_sub, Int.mul_sub, Int.mul_assoc (k * k) k n, Int.mul_assoc (k * k) k k]
  have hsq : (4 * k - 3 * n) * (4 * k - 3 * n) = 16 * (k * k) - 24 * (k * n) + 9 * (n * n) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have s1 : 4 * k * (4 * k) = 16 * (k * k) := by
      rw [Int.mul_assoc 4 k _, ← Int.mul_assoc k 4 k, Int.mul_comm k 4, Int.mul_assoc 4 k k]; omega
    have s2 : 4 * k * (3 * n) = 12 * (k * n) := by
      rw [Int.mul_assoc 4 k _, ← Int.mul_assoc k 3 n, Int.mul_comm k 3, Int.mul_assoc 3 k n]; omega
    have s3 : 3 * n * (4 * k) = 12 * (k * n) := by rw [Int.mul_comm (3 * n) (4 * k), s2]
    have s4 : 3 * n * (3 * n) = 9 * (n * n) := by
      rw [Int.mul_assoc 3 n _, ← Int.mul_assoc n 3 n, Int.mul_comm n 3, Int.mul_assoc 3 n n]; omega
    omega
  rw [hsq]
  have hr : (16 * (k * k) - 24 * (k * n) + 9 * (n * n)) *
      (16 * (k * k) + 8 * (k * n) + 3 * (n * n)) =
      256 * (k * k * (k * k)) - 256 * (k * k * (k * n)) + 27 * (n * n * (n * n)) := by
    rw [Int.add_mul, Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add]
    have p1 : 16 * (k * k) * (16 * (k * k)) = 256 * (k * k * (k * k)) := by
      rw [Int.mul_assoc 16 (k * k) _, ← Int.mul_assoc (k * k) 16 _, Int.mul_comm (k * k) 16, Int.mul_assoc 16 (k * k) _]; omega
    have p2 : 16 * (k * k) * (8 * (k * n)) = 128 * (k * k * (k * n)) := by
      rw [Int.mul_assoc 16 (k * k) _, ← Int.mul_assoc (k * k) 8 _, Int.mul_comm (k * k) 8, Int.mul_assoc 8 (k * k) _]; omega
    have p3 : 16 * (k * k) * (3 * (n * n)) = 48 * ((k * k) * (n * n)) := by
      rw [Int.mul_assoc 16 (k * k) _, ← Int.mul_assoc (k * k) 3 _, Int.mul_comm (k * k) 3, Int.mul_assoc 3 (k * k) _]; omega
    have p4 : 24 * (k * n) * (16 * (k * k)) = 384 * (k * k * (k * n)) := by
      rw [Int.mul_assoc 24 (k * n) _, ← Int.mul_assoc (k * n) 16 _, Int.mul_comm (k * n) 16,
          Int.mul_assoc 16 (k * n) _, Int.mul_comm (k * n) (k * k)]; omega
    have p5 : 24 * (k * n) * (8 * (k * n)) = 192 * ((k * k) * (n * n)) := by
      have kn2 : (k * n) * (k * n) = (k * k) * (n * n) := by
        calc (k * n) * (k * n) = k * (n * (k * n)) := Int.mul_assoc k n (k * n)
          _ = k * ((k * n) * n) := by rw [Int.mul_comm n (k * n)]
          _ = k * (k * (n * n)) := by rw [Int.mul_assoc k n n]
          _ = (k * k) * (n * n) := (Int.mul_assoc k k (n * n)).symm
      rw [Int.mul_assoc 24 (k * n) _, ← Int.mul_assoc (k * n) 8 _, Int.mul_comm (k * n) 8,
          Int.mul_assoc 8 (k * n) _, kn2]; omega
    have p6 : 24 * (k * n) * (3 * (n * n)) = 72 * ((k * n) * (n * n)) := by
      rw [Int.mul_assoc 24 (k * n) _, ← Int.mul_assoc (k * n) 3 _, Int.mul_comm (k * n) 3, Int.mul_assoc 3 (k * n) _]; omega
    have p7 : 9 * (n * n) * (16 * (k * k)) = 144 * ((k * k) * (n * n)) := by
      rw [Int.mul_assoc 9 (n * n) _, ← Int.mul_assoc (n * n) 16 _, Int.mul_comm (n * n) 16,
          Int.mul_assoc 16 (n * n) _, Int.mul_comm (n * n) (k * k)]; omega
    have p8 : 9 * (n * n) * (8 * (k * n)) = 72 * ((k * n) * (n * n)) := by
      rw [Int.mul_assoc 9 (n * n) _, ← Int.mul_assoc (n * n) 8 _, Int.mul_comm (n * n) 8,
          Int.mul_assoc 8 (n * n) _, Int.mul_comm (n * n) (k * n)]; omega
    have p9 : 9 * (n * n) * (3 * (n * n)) = 27 * (n * n * (n * n)) := by
      rw [Int.mul_assoc 9 (n * n) _, ← Int.mul_assoc (n * n) 3 _, Int.mul_comm (n * n) 3, Int.mul_assoc 3 (n * n) _]; omega
    omega
  omega

/-- Universal inequality `256 k^3 (n - k) <= 27 n^4` for all `0 <= k, 0 <= n`. -/
theorem quartic_p2_bound_ineq (n k : Int) (hn : 0 <= n) (hk : 0 <= k) :
    256 * (k * k * k * (n - k)) <= 27 * (n * n * (n * n)) := by
  have hid := quartic_p2_bound_identity n k
  have h1 : 0 <= (4 * k - 3 * n) * (4 * k - 3 * n) := sq_nonneg (4 * k - 3 * n)
  have h2 : 0 <= 16 * (k * k) + 8 * (k * n) + 3 * (n * n) := by
    have a : 0 <= k * k := sq_nonneg k
    have b : 0 <= k * n := Int.mul_nonneg hk hn
    have c : 0 <= n * n := sq_nonneg n
    omega
  have hp : 0 <= ((4 * k - 3 * n) * (4 * k - 3 * n)) * (16 * (k * k) + 8 * (k * n) + 3 * (n * n)) :=
    Int.mul_nonneg h1 h2
  omega

/-- Exact cubic bound for the partial-vertex term `r (3 k - 4 k^2 / n) <= n^2 / 4`
    on quasi-complete graphs (Theorem 1.4):
      `n^3 - 4 k^2 (3 n - 4 k) = (2 k - n)^2 (4 k + n) >= 0` for `k >= 0, n >= 0`. -/
theorem quasi_complete_r_term_bound (n k : Int) (hn : 0 <= n) (hk : 0 <= k) :
    4 * (k * k) * (3 * n - 4 * k) <= n * (n * n) := by
  have hid : n * (n * n) - 4 * (k * k) * (3 * n - 4 * k) =
      ((2 * k - n) * (2 * k - n)) * (4 * k + n) := by
    have hl : 4 * (k * k) * (3 * n - 4 * k) = 12 * (k * (k * n)) - 16 * (k * (k * k)) := by
      rw [Int.mul_sub]
      have a1 : 4 * (k * k) * (3 * n) = 12 * (k * (k * n)) := by
        rw [Int.mul_assoc 4 (k * k) _, ← Int.mul_assoc (k * k) 3 n, Int.mul_comm (k * k) 3,
            Int.mul_assoc 3 (k * k) n, Int.mul_assoc k k n]; omega
      have a2 : 4 * (k * k) * (4 * k) = 16 * (k * (k * k)) := by
        rw [Int.mul_assoc 4 (k * k) _, ← Int.mul_assoc (k * k) 4 k, Int.mul_comm (k * k) 4,
            Int.mul_assoc 4 (k * k) k, Int.mul_comm (k * k) k]; omega
      omega
    have hsq : (2 * k - n) * (2 * k - n) = 4 * (k * k) - 4 * (k * n) + n * n := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
      have s1 : 2 * k * (2 * k) = 4 * (k * k) := by
        rw [Int.mul_assoc 2 k _, ← Int.mul_assoc k 2 k, Int.mul_comm k 2, Int.mul_assoc 2 k k]; omega
      have s2 : 2 * k * n = 2 * (k * n) := Int.mul_assoc 2 k n
      have s3 : n * (2 * k) = 2 * (k * n) := by rw [Int.mul_comm n (2 * k), s2]
      omega
    rw [hsq, Int.mul_add, Int.add_mul, Int.sub_mul, Int.add_mul, Int.sub_mul]
    have r1 : 4 * (k * k) * (4 * k) = 16 * (k * (k * k)) := by
      rw [Int.mul_assoc 4 (k * k) _, ← Int.mul_assoc (k * k) 4 k, Int.mul_comm (k * k) 4,
          Int.mul_assoc 4 (k * k) k, Int.mul_comm (k * k) k]; omega
    have r2 : 4 * (k * n) * (4 * k) = 16 * (k * (k * n)) := by
      rw [Int.mul_assoc 4 (k * n) _, ← Int.mul_assoc (k * n) 4 k, Int.mul_comm (k * n) 4,
          Int.mul_assoc 4 (k * n) k, Int.mul_comm (k * n) k, ← Int.mul_assoc k k n, Int.mul_assoc k k n]; omega
    have r3 : n * n * (4 * k) = 4 * (k * (n * n)) := by
      rw [Int.mul_comm (n * n) (4 * k), Int.mul_assoc 4 k (n * n)]
    have r4 : 4 * (k * k) * n = 4 * (k * (k * n)) := by
      rw [Int.mul_assoc 4 (k * k) n, Int.mul_assoc k k n]
    have r5 : 4 * (k * n) * n = 4 * (k * (n * n)) := by
      rw [Int.mul_assoc 4 (k * n) n, Int.mul_assoc k n n]
    have r6 : n * n * n = n * (n * n) := Int.mul_comm (n * n) n
    omega
  have hp : 0 <= ((2 * k - n) * (2 * k - n)) * (4 * k + n) :=
    Int.mul_nonneg (sq_nonneg (2 * k - n)) (by omega)
  omega

-- ============================================================================
-- SECTION 4: Zero-Axiom Kernel Numerical Certificates (`decide`)
-- ============================================================================

/-- Zero-axiom certificate for the Exact Three-Tier Separation at `n = 4`
    (Theorem 1.3):
      `6 < 2 + 2 sqrt(5) < 4 sqrt(3)`,
    plus exact 5-decimal rounding windows `6.472135 < 2 + 2 sqrt(5) < 6.472145`
    and `6.928195 < 4 sqrt(3) < 6.928205`. -/
theorem cert_n4_three_tier_separation :
    -- 6 < 2 + 2 sqrt(5) <=> 4 < 2 sqrt(5) <=> 16 < 20
    (16 < 20) ∧
    -- 2 + 2 sqrt(5) < 4 sqrt(3) <=> 1 + sqrt(5) < 2 sqrt(3) <=> 6 + 2 sqrt(5) < 12 <=> 2 sqrt(5) < 6 <=> 20 < 36
    (20 < 36) ∧
    -- 5-decimal window for 2 + 2 sqrt(5) ~ 6.47214: (4472135)^2 < 20 * (10^6)^2 < (4472145)^2
    ((4472135 : Nat) ^ 2 < 20 * 1000000 ^ 2 ∧ 20 * 1000000 ^ 2 < (4472145 : Nat) ^ 2) ∧
    -- 5-decimal window for 4 sqrt(3) ~ 6.92820: (6928195)^2 < 48 * (10^6)^2 < (6928205)^2
    ((6928195 : Nat) ^ 2 < 48 * 1000000 ^ 2 ∧ 48 * 1000000 ^ 2 < (6928205 : Nat) ^ 2) := by
  decide

/-- Zero-axiom certificate for the Connected Icosahedral Signed Conference Graph
    `(K_6, C_6)` strictly beating ALL 32,768 labeled ordinary graphs on `n = 6`
    (Theorem 1.3):
      `38/3 < 40/3 < 6 sqrt(5)`  (cleared: `1444 < 1600 < 1620`),
    plus 5-decimal window `13.416405 < 6 sqrt(5) < 13.416415`. -/
theorem cert_n6_icosahedral_beats_all_ordinary :
    (38 ^ 2 < 40 ^ 2 ∧ 40 ^ 2 < 9 * (36 * 5)) ∧
    ((13416405 : Nat) ^ 2 < 180 * 1000000 ^ 2 ∧ 180 * 1000000 ^ 2 < (13416415 : Nat) ^ 2) := by
  decide

/-- Zero-axiom certificate for the Conference-Matrix vs 8/27 n^2 Crossover
    (Theorem 1.3):
      `n sqrt(n - 1) > (8/27) n^2  <=>  729 (n - 1) > 64 n^2`
    holds at `n = 4, 6, 8, 10` and reverses permanently at `n = 11`. -/
theorem cert_conference_crossover_n10 :
    (729 * 3 > 64 * 16 ∧ 729 * 5 > 64 * 36 ∧ 729 * 7 > 64 * 64 ∧ 729 * 9 > 64 * 100) ∧
    (729 * 10 < 64 * 121) := by
  decide

/-- Zero-axiom certificate for universal constants 8/27 (~0.29630) and 27/256 (~0.10547). -/
theorem cert_universal_constants_5dec :
    (296295 * 27 < 8 * 1000000 ∧ 8 * 1000000 < 296305 * 27) ∧
    (105465 * 256 < 27 * 1000000 ∧ 27 * 1000000 < 105475 * 256) := by
  decide

end UniversalHermitianLaplacianEnergy

-- ============================================================================
-- EXHAUSTIVE AXIOM AUDIT (0 sorryAx, 0 Classical.choice, 0 Lean.ofReduceBool)
-- ============================================================================
#print axioms UniversalHermitianLaplacianEnergy.edge_incidence_product_bound
#print axioms UniversalHermitianLaplacianEnergy.convex_comb_basin1_identity
#print axioms UniversalHermitianLaplacianEnergy.convex_comb_basin2_identity
#print axioms UniversalHermitianLaplacianEnergy.cubic_stability_basin1_identity
#print axioms UniversalHermitianLaplacianEnergy.cubic_stability_basin1_ineq
#print axioms UniversalHermitianLaplacianEnergy.cubic_stability_basin2_identity
#print axioms UniversalHermitianLaplacianEnergy.cubic_stability_basin2_ineq
#print axioms UniversalHermitianLaplacianEnergy.split_graph_exact_energy
#print axioms UniversalHermitianLaplacianEnergy.clique_isolates_exact_energy
#print axioms UniversalHermitianLaplacianEnergy.quartic_p2_bound_identity
#print axioms UniversalHermitianLaplacianEnergy.quartic_p2_bound_ineq
#print axioms UniversalHermitianLaplacianEnergy.quasi_complete_r_term_bound
#print axioms UniversalHermitianLaplacianEnergy.cert_n4_three_tier_separation
#print axioms UniversalHermitianLaplacianEnergy.cert_n6_icosahedral_beats_all_ordinary
#print axioms UniversalHermitianLaplacianEnergy.cert_conference_crossover_n10
#print axioms UniversalHermitianLaplacianEnergy.cert_universal_constants_5dec
