/-!
F133 Lean 4.36.0 Auxiliary Constructive Kernel (Mathlib-free).
Proves 16 public integer arithmetic, divisibility, dimension-balance,
Chebyshev recurrence (T_m(2), V_m(2)), and Pell-Lucas (H_m) theorems
supporting the analytic theorems of F133 on crown graphs S_n^0 and Mobius
ladders M_{2n}.
Honest boundary: formalizes these 16 public scalar/recurrence theorems rather
than general Z-module Smith normal form classification.
-/

namespace FrontierF133

/-- Chebyshev T_m(2) sequence satisfying u_{k+1} = 4*u_k - u_{k-1}, u_0 = 1, u_1 = 2. -/
def chebT2 : Nat → Int
  | 0 => 1
  | 1 => 2
  | k + 2 => 4 * chebT2 (k + 1) - chebT2 k

/-- Chebyshev V_m(2) sequence for odd Mobius L: v_0 = 1, v_1 = 3, v_{k+1} = 4*v_k - v_{k-1}. -/
def chebV4 : Nat → Int
  | 0 => 1
  | 1 => 3
  | k + 2 => 4 * chebV4 (k + 1) - chebV4 k

/-- Half Pell-Lucas sequence H_m: H_0 = 1, H_1 = 1, H_{k+2} = 2*H_{k+1} + H_k. -/
def pellLucasH : Nat → Int
  | 0 => 1
  | 1 => 1
  | k + 2 => 2 * pellLucasH (k + 1) + pellLucasH k

private theorem quad4_step (a b : Int) :
    (4 * b - a) * (4 * b - a) - 4 * (4 * b - a) * b + b * b = b * b - 4 * b * a + a * a := by
  have h1 : (4 * b - a) * (4 * b - a) - 4 * (4 * b - a) * b =
      (4 * b - a) * (4 * b - a) - (4 * b - a) * (4 * b) := by
    have ha : 4 * (4 * b - a) * b = (4 * b - a) * (4 * b) := by
      rw [Int.mul_comm 4 (4 * b - a), Int.mul_assoc (4 * b - a) 4 b]
    rw [ha]
  have h2 : (4 * b - a) * (4 * b - a) - (4 * b - a) * (4 * b) =
      (4 * b - a) * ((4 * b - a) - 4 * b) := (Int.mul_sub (4 * b - a) (4 * b - a) (4 * b)).symm
  have h3 : (4 * b - a) - 4 * b = -a := by omega
  have h4 : (4 * b - a) * (-a) = -(4 * b * a - a * a) := by
    rw [Int.mul_neg, Int.sub_mul]
  have h5 : 4 * b * a = 4 * a * b := by
    rw [Int.mul_assoc 4 b a, Int.mul_comm b a, ← Int.mul_assoc 4 a b]
  rw [h1, h2, h3, h4]
  omega

private theorem pell_step (a b : Int) :
    (2 * b + a) * (2 * b + a) - 2 * (2 * b + a) * b - b * b = -(b * b - 2 * b * a - a * a) := by
  have h1 : (2 * b + a) * (2 * b + a) - 2 * (2 * b + a) * b =
      (2 * b + a) * (2 * b + a) - (2 * b + a) * (2 * b) := by
    have ha : 2 * (2 * b + a) * b = (2 * b + a) * (2 * b) := by
      rw [Int.mul_comm 2 (2 * b + a), Int.mul_assoc (2 * b + a) 2 b]
    rw [ha]
  have h2 : (2 * b + a) * (2 * b + a) - (2 * b + a) * (2 * b) =
      (2 * b + a) * ((2 * b + a) - 2 * b) := (Int.mul_sub (2 * b + a) (2 * b + a) (2 * b)).symm
  have h3 : (2 * b + a) - 2 * b = a := by omega
  have h4 : (2 * b + a) * a = 2 * b * a + a * a := Int.add_mul (2 * b) a a
  have h5 : 2 * b * a = 2 * a * b := by
    rw [Int.mul_assoc 2 b a, Int.mul_comm b a, ← Int.mul_assoc 2 a b]
  rw [h1, h2, h3, h4]
  omega

-- 1. Crown graph L/Q invariant-factor divisibility chain:
-- (n - 2) | n*(n - 2) | n*(n - 1)*(n - 2).
theorem crown_lq_divisibility_chain (n : Nat) :
    (n - 2) ∣ (n * (n - 2)) ∧ (n * (n - 2)) ∣ (n * (n - 1) * (n - 2)) := by
  constructor
  · exact ⟨n, Nat.mul_comm n (n - 2)⟩
  · refine ⟨n - 1, ?_⟩
    rw [Nat.mul_assoc, Nat.mul_comm (n - 1) (n - 2), ← Nat.mul_assoc]

-- 2. Crown distance tail divisibility: for g in {1, 3}, (2*g) | (6*q).
theorem crown_dist_tail_div (g q : Nat) (hg : g = 1 ∨ g = 3) :
    (2 * g) ∣ (6 * q) := by
  rcases hg with rfl | rfl
  · refine ⟨3 * q, ?_⟩; omega
  · refine ⟨q, ?_⟩; omega

-- 3. Crown distance rank balance for n >= 4: 2 + (n - 3) + 2 + (n - 1) = 2*n.
theorem crown_dist_dim_balance (n : Nat) (hn : 4 ≤ n) :
    2 + (n - 3) + 2 + (n - 1) = 2 * n := by omega

-- 4. Crown L/Q dimension balance for n >= 3: n + 1 + (n - 3) + 2 = 2*n.
theorem crown_lq_dim_balance (n : Nat) (hn : 3 ≤ n) :
    n + 1 + (n - 3) + 2 = 2 * n := by omega

-- 5. Chebyshev T_m(2) Cassini invariant: T_{k+1}^2 - 4*T_{k+1}*T_k + T_k^2 = -3.
theorem chebT2_cassini (k : Nat) :
    chebT2 (k + 1) * chebT2 (k + 1) - 4 * chebT2 (k + 1) * chebT2 k + chebT2 k * chebT2 k = -3 := by
  induction k with
  | zero => decide
  | succ k ih =>
    have hrec : chebT2 (k + 2) = 4 * chebT2 (k + 1) - chebT2 k := rfl
    rw [hrec, quad4_step (chebT2 k) (chebT2 (k + 1))]
    exact ih

-- 6. Chebyshev V_m(2) quadratic invariant: v_{k+1}^2 - 4*v_{k+1}*v_k + v_k^2 = -2.
theorem chebV4_quadratic_inv (k : Nat) :
    chebV4 (k + 1) * chebV4 (k + 1) - 4 * chebV4 (k + 1) * chebV4 k + chebV4 k * chebV4 k = -2 := by
  induction k with
  | zero => decide
  | succ k ih =>
    have hrec : chebV4 (k + 2) = 4 * chebV4 (k + 1) - chebV4 k := rfl
    rw [hrec, quad4_step (chebV4 k) (chebV4 (k + 1))]
    exact ih

-- 7. Parity invariance of chebV4: every v_m is odd (v_m % 2 = 1).
private theorem chebV4_pair_odd (m : Nat) :
    chebV4 m % 2 = 1 ∧ chebV4 (m + 1) % 2 = 1 := by
  induction m with
  | zero => decide
  | succ k ih =>
    have hrec : chebV4 (k + 2) = 4 * chebV4 (k + 1) - chebV4 k := rfl
    have hkm : chebV4 k % 2 = 1 := ih.1
    exact ⟨ih.2, by rw [hrec]; omega⟩

theorem chebV4_always_odd (m : Nat) : chebV4 m % 2 = 1 :=
  (chebV4_pair_odd m).1

-- 8. Pell-Lucas Cassini identity: (H_{k+1}^2 - 2*H_{k+1}*H_k - H_k^2)^2 = 4.
theorem pellLucasH_cassini_sq (k : Nat) :
    (pellLucasH (k + 1) * pellLucasH (k + 1) - 2 * pellLucasH (k + 1) * pellLucasH k - pellLucasH k * pellLucasH k) *
      (pellLucasH (k + 1) * pellLucasH (k + 1) - 2 * pellLucasH (k + 1) * pellLucasH k - pellLucasH k * pellLucasH k) = 4 := by
  induction k with
  | zero => decide
  | succ k ih =>
    have hrec : pellLucasH (k + 2) = 2 * pellLucasH (k + 1) + pellLucasH k := rfl
    rw [hrec, pell_step (pellLucasH k) (pellLucasH (k + 1)), Int.neg_mul_neg]
    exact ih

-- 9. Mobius odd-distance core top invariant divisor bound: (n + 1)^2 - 2 >= 2 for n >= 1.
theorem mobius_odd_dist_top_ge2 (n : Nat) (hn : 1 ≤ n) :
    2 ≤ (n + 1) * (n + 1) - 2 := by
  have h1 : 2 * 2 ≤ (n + 1) * (n + 1) := Nat.mul_le_mul (by omega) (by omega)
  omega

-- 10. Mobius even-distance factor bound: 2*m^2 + 2*m - 1 >= 3 for m >= 1.
theorem mobius_even_dist_factor_ge3 (m : Nat) (hm : 1 ≤ m) :
    3 ≤ 2 * m * m + 2 * m - 1 := by
  have h1 : 1 ≤ m * m := Nat.mul_le_mul hm hm
  have h2 : 2 * m * m = 2 * (m * m) := Nat.mul_assoc 2 m m
  omega

-- 11. Mobius adjacency mod-6 period split.
theorem mobius_adj_mod6_split (n : Nat) (h3 : 3 ∣ n) :
    (n % 2 = 1 → n % 6 = 3) ∧ (n % 2 = 0 → n % 6 = 0) := by
  constructor <;> omega

-- 12. Crown L(S_4^0) Kirchhoff spanning-tree count tau(S_4^0) = tau(Q_3) = prod s_i^+(L) = 384.
theorem crown_n4_tau_check :
    (4 - 2) * (4 * (4 - 2)) ^ (4 - 3) * (4 * (4 - 1) * (4 - 2)) = 384 := by decide

-- 13. Exact recurrence evaluations for M_10 (chebV4 2 = 11), M_12 (chebT2 3 = 26), and M_8 (pellLucasH 2 = 3).
theorem mobius_benchmark_evals :
    chebV4 2 = 11 ∧ chebT2 3 = 26 ∧ pellLucasH 2 = 3 := by
  refine ⟨by decide, by decide, by decide⟩

-- 14. Half Pell-Lucas parity invariance: H_m is odd for all m.
private theorem pellLucasH_pair_odd (m : Nat) :
    pellLucasH m % 2 = 1 ∧ pellLucasH (m + 1) % 2 = 1 := by
  induction m with
  | zero => decide
  | succ k ih =>
    have hrec : pellLucasH (k + 2) = 2 * pellLucasH (k + 1) + pellLucasH k := rfl
    have hkm : pellLucasH k % 2 = 1 := ih.1
    exact ⟨ih.2, by rw [hrec]; omega⟩

theorem pellLucasH_always_odd (m : Nat) : pellLucasH m % 2 = 1 :=
  (pellLucasH_pair_odd m).1

-- 15. Even Mobius Perron factor P_m = 2*m^2 + 2*m - 1 (valid for m >= 1) is always odd.
theorem mobius_Pm_always_odd (m : Nat) (hm : 1 ≤ m) :
    (2 * (m * m) + 2 * m - 1) % 2 = 1 := by
  have h1 : 1 ≤ m * m := Nat.mul_le_mul hm hm
  omega

-- 16. Mobius odd-distance Perron divisor parity: (n + 1)^2 - 2 is even for odd n.
theorem mobius_odd_dist_perron_even (k : Nat) :
    ((2 * k + 2) * (2 * k + 2) - 2) % 2 = 0 := by
  have h1 : 2 * k + 2 = 2 * (k + 1) := by omega
  have h2 : (2 * k + 2) * (2 * k + 2) = 2 * ((k + 1) * (2 * (k + 1))) := by
    rw [h1, Nat.mul_assoc]
  have hsub : 2 * ((k + 1) * (2 * (k + 1))) - 2 = 2 * ((k + 1) * (2 * (k + 1)) - 1) := by omega
  rw [h2, hsub]
  omega

end FrontierF133
