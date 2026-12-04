/-!
F136 Lean 4.36.0 Constructive Core Kernel (Mathlib-free).
Proves 16 exact scalar, design-parameter, determinant-factorization, Schur-reduction,
Kirchhoff tree-exponent, and distance-matrix cofactor identities matching F136.
Honest boundary: formalizes these 16 scalar/parameter identities over Int/Nat rather
than n x n incidence-matrix Smith normal forms over Z or Z_(p).
-/

namespace F136SymmetricDesignLeviCore

-- 1. Fundamental symmetric design parameter identity: lam * (v - 1) = k * (k - 1).
-- Equivalent shifted relation with order n0 = k - lam: k^2 - n0 = lam * v (stated over Int).
theorem symmetric_design_schur_shift (v k lam : Int)
    (hdes : lam * (v - 1) = k * (k - 1)) :
    k * k - (k - lam) = lam * v := by
  have h1 : k * (k - 1) = k * k - k := by rw [Int.mul_sub, Int.mul_one]
  have h2 : lam * (v - 1) = lam * v - lam := by rw [Int.mul_sub, Int.mul_one]
  omega

-- 2. Away from p | k, Levi Laplacian dimension split: v + 1 + (v - 2) + 1 = 2*v (for v >= 2).
theorem levi_away_from_k_dim (v : Nat) (hv : 2 <= v) :
    v + 1 + (v - 2) + 1 = 2 * v := by omega

-- 3. At p | k with p not dividing n0, Levi Laplacian unit-pivot split: (2*v - 2) + 1 + 1 = 2*v.
theorem levi_at_k_dim (v : Nat) (hv : 1 <= v) :
    (2 * v - 2) + 1 + 1 = 2 * v := by omega

-- 4. Bipartite Levi graph total vertex and edge counts: |V| = 2*v, |E| = v*k, 2*|E| = (2*v)*k.
theorem levi_handshake (v k : Nat) :
    2 * (v * k) = (2 * v) * k := by
  rw [← Nat.mul_assoc]

-- 5. Projective plane PG(2, q) parameters: v = q^2 + q + 1, k = q + 1, lam = 1 => k*(k-1) = v - 1.
theorem pg2q_design_identity (q : Int) :
    (q + 1) * q = (q * q + q + 1) - 1 := by
  have h : (q + 1) * q = q * q + q := by rw [Int.add_mul, Int.one_mul]
  omega

-- 6. Projective plane order coprimality parameter shift: (q + 1) - q = 1 (hence gcd(k, n0) = 1).
theorem pg2q_coprime_gap (q : Nat) :
    (q + 1) - q = 1 := by omega

-- 7. Hadamard 2-(4t-1, 2t-1, t-1) symmetric design parameter relation: lam*(v-1) = k*(k-1).
theorem hadamard_design_identity (t : Int) :
    (t - 1) * ((4 * t - 1) - 1) = (2 * t - 1) * ((2 * t - 1) - 1) := by
  have h1 : (t - 1) * (4 * t - 2) = 4 * (t * t) - 6 * t + 2 := by
    rw [Int.sub_mul, Int.mul_sub, Int.one_mul]
    have ha : t * (4 * t) = 4 * (t * t) := by
      rw [← Int.mul_assoc, Int.mul_comm t 4, Int.mul_assoc]
    have hb : t * 2 = 2 * t := Int.mul_comm t 2
    rw [ha, hb]
    omega
  have h2 : (2 * t - 1) * (2 * t - 2) = 4 * (t * t) - 6 * t + 2 := by
    rw [Int.sub_mul, Int.mul_sub, Int.one_mul]
    have hc : (2 : Int) * 2 = 4 := rfl
    have ha : (2 * t) * (2 * t) = 4 * (t * t) := by
      rw [Int.mul_assoc, ← Int.mul_assoc t 2 t, Int.mul_comm t 2, Int.mul_assoc, ← Int.mul_assoc 2 2 _, hc]
    have hb : (2 * t) * 2 = 4 * t := by
      rw [Int.mul_assoc, Int.mul_comm t 2, ← Int.mul_assoc, hc]
    rw [ha, hb]
    omega
  have hv : (4 * t - 1) - 1 = 4 * t - 2 := by omega
  have hk : (2 * t - 1) - 1 = 2 * t - 2 := by omega
  rw [hv, hk, h1, h2]

-- 8. Hadamard order coprimality gap: k - n0 = (2t-1) - t = t - 1 and 2*n0 - k = 1.
theorem hadamard_coprime_linear (t : Int) :
    2 * ((2 * t - 1) - (t - 1)) - (2 * t - 1) = 1 := by omega

-- 9. Complimentary symmetric design parameters: v' = v, k' = v - k, lam' = v - 2k + lam preserve k - lam.
theorem complement_design_order_invariant (v k lam : Int) :
    (v - k) - (v - 2 * k + lam) = k - lam := by omega

-- 10. Eigenvalue-pair norm identity in L(Gamma(N)): (k - r)*(k + r) = k^2 - n0 when r^2 = n0.
theorem levi_laplacian_eigenpair_prod (k r n0 : Int) (hr : r * r = n0) :
    (k - r) * (k + r) = k * k - n0 := by
  have h : (k - r) * (k + r) = k * k - r * r := by
    rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm r k]
    omega
  rw [h, hr]

-- 11. Distance trivial-subspace 2x2 determinant identity:
-- (2*(v - 1))^2 - (3*v - 2*k)^2 = (5*v - 2*k - 2) * (-v + 2*k - 2).
theorem levi_dist_triv_det_factor (v k : Int) :
    (2 * (v - 1)) * (2 * (v - 1)) - (3 * v - 2 * k) * (3 * v - 2 * k) =
      (5 * v - 2 * k - 2) * (-v + 2 * k - 2) := by
  have hdiff : ∀ x y : Int, x * x - y * y = (x + y) * (x - y) := by
    intro x y
    rw [Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm y x]
    omega
  have ha : 2 * (v - 1) + (3 * v - 2 * k) = 5 * v - 2 * k - 2 := by omega
  have hb : 2 * (v - 1) - (3 * v - 2 * k) = -v + 2 * k - 2 := by omega
  rw [hdiff (2 * (v - 1)) (3 * v - 2 * k), ha, hb]

-- 12. Trivial-subspace distance eigenvalues sum to 4*(v - 1).
theorem levi_dist_triv_trace (v : Int) :
    2 * (v - 1) + 2 * (v - 1) = 4 * (v - 1) := by omega

-- 13. Distance trivial-factor parity coupling: (5*v - 2*k - 2) - (v - 2*k + 2) = 4*(v - 1).
theorem levi_dist_factor_gap (v k : Int) :
    (5 * v - 2 * k - 2) - (v - 2 * k + 2) = 4 * (v - 1) := by omega

-- 14. Distance matrix odd-prime collapsed dimension balance (v >= 3): (v - 1) + (v - 2) + 3 = 2*v.
theorem levi_dist_odd_core_dim (v : Nat) (hv : 3 <= v) :
    (v - 1) + (v - 2) + 3 = 2 * v := by omega

-- 15. Closed-form Kirchhoff tree exponent sum for L(Gamma(N)): 1 + (v - 3) + 1 = v - 1 for v >= 3.
theorem levi_kirchhoff_factor_count (v : Nat) (hv : 3 <= v) :
    1 + (v - 3) + 1 = v - 1 := by omega

-- 16. Coprime-order SNF divisibility tower check: 1 | lam, lam | lam*v, lam*v | k*lam*v over Int.
theorem levi_global_snf_div_chain (k lam v : Int) :
    ((1 : Int) ∣ lam) ∧ (lam ∣ lam * v) ∧ (lam * v ∣ k * (lam * v)) := by
  refine ⟨Int.one_dvd lam, ⟨v, rfl⟩, ⟨k, ?_⟩⟩
  exact Int.mul_comm k (lam * v)

end F136SymmetricDesignLeviCore
