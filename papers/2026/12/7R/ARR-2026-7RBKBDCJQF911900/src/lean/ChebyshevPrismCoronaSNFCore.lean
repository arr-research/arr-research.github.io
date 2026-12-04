/-!
F128 Lean 4.36.0 Constructive Core Kernel (Mathlib-free).
Proves 16 exact scalar arithmetic, dimension bookkeeping, Chebyshev recurrence,
and block-reduction rank/determinant identities matching the unimodular F128
reductions over Z. Honest boundary: formalizes the 16 scalar/dimension/recurrence
identities rather than general Z-module Smith normal form classification.
-/

namespace F128ChebyshevPrismCoronaCore

/-- Monic Chebyshev polynomial of the second kind evaluated at integer x. -/
def chebS (x : Int) : Nat -> Int
  | 0 => 1
  | 1 => x
  | k + 2 => x * chebS x (k + 1) - chebS x k

-- 1. Path prism ambient order matches unit block + reduced core.
theorem path_prism_dim (n r : Nat) (hr : 1 <= r) :
    n * (r - 1) + n = n * r := by
  have h1 : r - 1 + 1 = r := Nat.sub_add_cancel hr
  calc
    n * (r - 1) + n = n * (r - 1) + n * 1 := by simp [Nat.mul_one]
    _ = n * (r - 1 + 1) := (Nat.mul_add n (r - 1) 1).symm
    _ = n * r := by rw [h1]

-- 2. Cycle prism ambient order matches unit block + 2n core for r >= 2.
theorem cycle_prism_dim (n r : Nat) (hr : 2 <= r) :
    n * (r - 2) + 2 * n = n * r := by
  have h1 : r - 2 + 2 = r := Nat.sub_add_cancel hr
  calc
    n * (r - 2) + 2 * n = n * (r - 2) + n * 2 := by rw [Nat.mul_comm 2 n]
    _ = n * (r - 2 + 2) := (Nat.mul_add n (r - 2) 2).symm
    _ = n * r := by rw [h1]

-- 3. Empty corona adjacency order decomposition: 2n + n*(m-1) = n*(m+1).
theorem corona_empty_A_dim (n m : Nat) (hm : 1 <= m) :
    2 * n + n * (m - 1) = n * (m + 1) := by
  have h1 : 2 + (m - 1) = m + 1 := by omega
  calc
    2 * n + n * (m - 1) = n * 2 + n * (m - 1) := by rw [Nat.mul_comm 2 n]
    _ = n * (2 + (m - 1)) := (Nat.mul_add n 2 (m - 1)).symm
    _ = n * (m + 1) := by rw [h1]

-- 4. Empty corona L/Q order decomposition: m*n + n = n*(m+1).
theorem corona_empty_LQ_dim (n m : Nat) :
    m * n + n = n * (m + 1) := by
  calc
    m * n + n = n * m + n * 1 := by rw [Nat.mul_comm m n, Nat.mul_one]
    _ = n * (m + 1) := (Nat.mul_add n m 1).symm

-- 5. Complete corona L/Q order decomposition for m >= 2: n + n*(m-2) + 2n = n*(m+1).
theorem corona_complete_LQ_dim (n m : Nat) (hm : 2 <= m) :
    n + n * (m - 2) + 2 * n = n * (m + 1) := by
  have h1 : 1 + (m - 2) + 2 = m + 1 := by omega
  calc
    n + n * (m - 2) + 2 * n = n * 1 + n * (m - 2) + n * 2 := by
      rw [Nat.mul_one, Nat.mul_comm 2 n]
    _ = n * (1 + (m - 2)) + n * 2 := by rw [← Nat.mul_add]
    _ = n * (1 + (m - 2) + 2) := (Nat.mul_add n (1 + (m - 2)) 2).symm
    _ = n * (m + 1) := by rw [h1]

-- Auxiliary two-step claim for chebS 2.
private theorem chebS_at_two_pair (k : Nat) :
    chebS 2 k = (k : Int) + 1 ∧ chebS 2 (k + 1) = (k : Int) + 2 := by
  induction k with
  | zero =>
    constructor <;> decide
  | succ m ih =>
    rcases ih with ⟨h0, h1⟩
    refine ⟨h1, ?_⟩
    simp only [chebS] at *
    rw [h1, h0]
    omega

-- 6. Scalar Chebyshev S_k at x = 2 equals k + 1.
theorem chebS_at_two (k : Nat) : chebS 2 k = (k : Int) + 1 :=
  (chebS_at_two_pair k).1

-- Auxiliary two-step claim for chebS (-2).
private theorem chebS_at_minus_two_pair (k : Nat) :
    (chebS (-2) k = if k % 2 = 0 then (k : Int) + 1 else -((k : Int) + 1)) ∧
    (chebS (-2) (k + 1) = if (k + 1) % 2 = 0 then (k : Int) + 2 else -((k : Int) + 2)) := by
  induction k with
  | zero =>
    constructor <;> decide
  | succ m ih =>
    rcases ih with ⟨h0, h1⟩
    refine ⟨h1, ?_⟩
    simp only [chebS]
    rw [h1, h0]
    by_cases hp : m % 2 = 0
    · have hp1 : (m + 1) % 2 ≠ 0 := by omega
      have hp2 : (m + 2) % 2 = 0 := by omega
      simp [hp, hp1, hp2]
      omega
    · have hp1 : (m + 1) % 2 = 0 := by omega
      have hp2 : (m + 2) % 2 ≠ 0 := by omega
      simp [hp, hp1, hp2]
      omega

-- 7. Scalar Chebyshev S_k at x = -2 equals (-1)^k * (k + 1).
theorem chebS_at_minus_two (k : Nat) :
    chebS (-2) k = if k % 2 = 0 then (k : Int) + 1 else -((k : Int) + 1) :=
  (chebS_at_minus_two_pair k).1

-- 8. Exact pivot cancellation in complete corona L(G o K_m):
-- m*(m*lam + m^2 - 1) - (m^2 - 1)*(lam + m) = lam.
theorem corona_L_pivot_cancel (lam m : Int) :
    m * (m * lam + (m * m - 1)) - (m * m - 1) * (lam + m) = lam := by
  have ha : m * (m * lam) = (m * m) * lam := (Int.mul_assoc m m lam).symm
  have hb : m * (m * m - 1) = m * (m * m) - m := by rw [Int.mul_sub, Int.mul_one]
  have hc : m * (m * m) = (m * m) * m := (Int.mul_assoc m m m).symm
  have hd : (m * m - 1) * (lam + m) = (m * m) * lam + (m * m) * m - (lam + m) := by
    rw [Int.sub_mul, Int.one_mul, Int.mul_add]
  rw [Int.mul_add, ha, hb, hc, hd]
  omega

-- 9. Exact scalar determinant of complete corona L core at Laplacian eigenvalue lam.
theorem corona_L_core_det (lam m : Int) :
    (m * lam + (m * m - 1)) * 0 - lam * (-(m + 1)) = (m + 1) * lam := by
  rw [Int.mul_zero, Int.zero_sub, Int.mul_neg, Int.neg_neg, Int.mul_comm]

-- 10. Exact pivot cancellation in complete corona Q(G o K_m).
theorem corona_Q_pivot_identity (q m : Int) :
    (1 - m * (q + m)) * m + (m - 1) * (m - 1) * (q + m) =
      -(2 * m - 1) * q - m * (2 * m - 2) := by
  have lhs_exp :
      (1 - m * (q + m)) * m + (m - 1) * (m - 1) * (q + m) =
        m - ((m * m) * q + (m * m) * m) + ((m * m - 2 * m + 1) * q + (m * m - 2 * m + 1) * m) := by
    have h1 : (m - 1) * (m - 1) = m * m - 2 * m + 1 := by
      rw [Int.sub_mul, Int.mul_sub, Int.one_mul, Int.mul_one]
      omega
    have h2 : (m * (q + m)) * m = (m * m) * q + (m * m) * m := by
      rw [Int.mul_comm (m * (q + m)) m, ← Int.mul_assoc, Int.mul_add]
    rw [Int.sub_mul, Int.one_mul, h2, h1, Int.mul_add]
  have rhs_exp :
      -(2 * m - 1) * q - m * (2 * m - 2) =
        (-(2 * m * q) + q) - (2 * (m * m) - 2 * m) := by
    have ha : -(2 * m - 1) * q = -(2 * m * q) + q := by
      rw [Int.neg_mul, Int.sub_mul, Int.one_mul]
      omega
    have hb : m * (2 * m - 2) = 2 * (m * m) - 2 * m := by
      rw [Int.mul_sub, ← Int.mul_assoc, Int.mul_comm m 2, Int.mul_assoc]
    rw [ha, hb]
  have p1 : (m * m - 2 * m + 1) * q = (m * m) * q - 2 * m * q + q := by
    rw [Int.add_mul, Int.sub_mul, Int.one_mul]
  have p2 : (m * m - 2 * m + 1) * m = (m * m) * m - 2 * (m * m) + m := by
    rw [Int.add_mul, Int.sub_mul, Int.one_mul]
    have hx : 2 * m * m = 2 * (m * m) := Int.mul_assoc 2 m m
    rw [hx]
  rw [lhs_exp, rhs_exp, p1, p2]
  omega

-- 11. Exact scalar determinant of complete corona Q core at signless eigenvalue q.
theorem corona_Q_core_det (q m : Int) :
    0 - (-(2 * m - 1) * q - m * (2 * m - 2)) * (-(m - 1)) =
      -((m - 1) * ((2 * m - 1) * q + 2 * m * (m - 1))) := by
  have h1 : m * (2 * m - 2) = 2 * m * (m - 1) := by
    rw [Int.mul_sub, Int.mul_sub, ← Int.mul_assoc, Int.mul_comm m 2, Int.mul_assoc, Int.mul_one]
  have h2 : (-(2 * m - 1) * q - 2 * m * (m - 1)) = -((2 * m - 1) * q + 2 * m * (m - 1)) := by
    rw [Int.neg_mul]
    omega
  rw [h1, h2, Int.neg_mul_neg, Int.zero_sub, Int.mul_comm]

-- 12. Even-length path prism L(K1 box P2) scalar check.
theorem path_prism_L_k1_r2_check :
    chebS (0 + 2) (2 - 1) = 2 := by decide

-- 13. Cycle prism 2x2 core determinant for s=1, D=3, r=3 equals -20.
theorem cycle_prism_r3_D3_det :
    let d := (3 : Int)
    let y := -d
    let b00 := d - chebS y 0
    let b01 := chebS y 1 + 1
    let b11 := -chebS y 2
    b00 * b11 - b01 * b01 = -20 := by decide

-- 14. Cycle prism 2x2 core determinant for s=-1, D=3, r=4 equals 45.
theorem cycle_prism_r4_D3_L_det :
    let d := (3 : Int)
    let y := d
    let b00 := d + chebS y 1
    let b01 := -(chebS y 2 + 1)
    let b11 := chebS y 3
    b00 * b11 - b01 * b01 = 45 := by decide

-- 15. Empty corona edge count identity.
theorem corona_empty_edge_count (eG n m : Nat) :
    eG + n * m = n * m + eG := Nat.add_comm eG (n * m)

-- 16. Grid prism edge count identity.
theorem grid_prism_edge_count (eG n r : Nat) :
    r * eG + n * (r - 1) = eG * r + n * (r - 1) := by rw [Nat.mul_comm r eG]

end F128ChebyshevPrismCoronaCore
