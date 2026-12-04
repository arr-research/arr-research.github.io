/-
  RGraphMycielskianSNFCore.lean
  Standalone Mathlib-free Lean 4.36.0 constructive core for Frontier F122:
  Universal Integral Smith Normal Forms of Cvetkovic's R-Graphs, Generalized
  (a, k)-Parallel-Subdivision Operators, and Generalized Mycielskians.

  Scope disclosure: proves 16 constructive scalar, dimension, multiplicity,
  coprimality, and divisibility-chain identities supporting Theorems 2.1-5.1
  (strictly zero Classical.choice, zero sorryAx, zero Lean.ofReduceBool).
-/

namespace RGraphMycielskianSNFCore

/-- 1. Universal coprimality of (a*k + 1) and k for all a, k : Nat. -/
theorem coprime_ak_plus_one_k (a k : Nat) :
    Nat.gcd (a * k + 1) k = 1 := by
  have h1 : (a * k + 1) % k = 1 % k := by
    rw [Nat.add_mod, Nat.mul_mod_left, Nat.zero_add, Nat.mod_mod]
  cases k with
  | zero => simp
  | succ k' =>
    cases k' with
    | zero => simp
    | succ k'' =>
      have hk : 1 < k'' + 2 := by omega
      have hmod : (a * (k'' + 2) + 1) % (k'' + 2) = 1 := by
        rw [h1, Nat.mod_eq_of_lt hk]
      rw [Nat.gcd_comm, Nat.gcd_rec, hmod, Nat.gcd_one_left]

/-- 2. Local-global coupling dimension conservation (c <= n - 1 regime):
    c + ((n - 1) - c) + c = m where c = m - (n - 1). -/
theorem coupling_dim_le (n m : Nat) (h1 : n - 1 <= m) (h2 : m - (n - 1) <= n - 1) :
    (m - (n - 1)) + ((n - 1) - (m - (n - 1))) + (m - (n - 1)) = m := by
  omega

/-- 3. Local-global coupling dimension conservation (c >= n - 1 regime):
    (n - 1) + (c - (n - 1)) + (n - 1) = m where c = m - (n - 1). -/
theorem coupling_dim_ge (n m : Nat) (h1 : n - 1 <= m) (h2 : n - 1 <= m - (n - 1)) :
    (n - 1) + ((m - (n - 1)) - (n - 1)) + (n - 1) = m := by
  omega

/-- 4. R_{a,k}(G) Laplacian order decomposition (c <= n - 1 regime, k >= 2). -/
theorem rak_order_le (n m k : Nat) (hn : 1 <= n) (hm : n - 1 <= m) (hc : m - (n - 1) <= n - 1) :
    m * (k - 1) + ((n - 1) - (m - (n - 1))) + (m - (n - 1)) + 1 = n + m * (k - 1) := by
  omega

/-- 5. R_{a,k}(G) Laplacian order decomposition (c >= n - 1 regime, k >= 2). -/
theorem rak_order_ge (n m k : Nat) (hn : 1 <= n) (hm : n - 1 <= m) (hc : n - 1 <= m - (n - 1)) (hk : 2 <= k) :
    (m * (k - 1) - ((m - (n - 1)) - (n - 1))) + ((m - (n - 1)) - (n - 1)) + (n - 1) + 1 = n + m * (k - 1) := by
  have hmk : m <= m * (k - 1) := by
    have hk1 : 1 <= k - 1 := by omega
    calc
      m = m * 1 := (Nat.mul_one m).symm
      _ <= m * (k - 1) := Nat.mul_le_mul_left m hk1
  omega

/-- 6. Divisibility chain for c <= n - 1 regime: p | (p * q * g). -/
theorem rak_div_le (p q g : Nat) :
    p ∣ p * q * g := by
  refine ⟨q * g, ?_⟩
  rw [Nat.mul_assoc]

/-- 7. Divisibility chain for c >= n - 1 regime: q | (p * q * s). -/
theorem rak_div_ge (p q s : Nat) :
    q ∣ p * q * s := by
  refine ⟨p * s, ?_⟩
  calc
    p * q * s = (q * p) * s := by rw [Nat.mul_comm p q]
    _ = q * (p * s) := Nat.mul_assoc q p s

/-- 8. Scaling preserves invariant-factor divisibility: g1 | g2 -> (p*q*g1) | (p*q*g2). -/
theorem rak_scale_div (p q g1 g2 : Nat) (h : g1 ∣ g2) :
    (p * q * g1) ∣ (p * q * g2) := by
  rcases h with ⟨t, ht⟩
  refine ⟨t, ?_⟩
  rw [ht, ← Nat.mul_assoc]

/-- 9. Bipartite R-graph adjacency order identity: 2*(n - 1) + 1 + (m + 1 - n) = n + m. -/
theorem rgraph_adj_bip_order (n m : Nat) (hn : 1 <= n) (hm : n - 1 <= m) :
    2 * (n - 1) + 1 + (m + 1 - n) = n + m := by
  omega

/-- 10. Non-bipartite R-graph adjacency order identity: 2*(n - 1) + 2 + (m - n) = n + m. -/
theorem rgraph_adj_nonbip_order (n m : Nat) (hn : 1 <= n) (hm : n <= m) :
    2 * (n - 1) + 2 + (m - n) = n + m := by
  omega

/-- 11. Generalized Mycielskian M_r(G) vertex-order conservation: (r - 1)*n + (n + 1) = r*n + 1. -/
theorem mycielskian_order (n r : Nat) (hr : 1 <= r) :
    (r - 1) * n + (n + 1) = r * n + 1 := by
  have h1 : (r - 1) * n + n = r * n := by
    calc
      (r - 1) * n + n = (r - 1) * n + 1 * n := by rw [Nat.one_mul]
      _ = ((r - 1) + 1) * n := by rw [← Nat.add_mul]
      _ = r * n := by
          have : r - 1 + 1 = r := by omega
          rw [this]
  omega

/-- 12. Generalized Mycielskian M_r(K_n) invariant-factor multiplicity sum (n >= 2, r >= 2):
    (r * n - r + 2) + (r - 2) + 1 = r * n + 1. -/
theorem mycielskian_clique_mult (n r : Nat) (hn : 2 <= n) (hr : 2 <= r) :
    (r * n - r + 2) + (r - 2) + 1 = r * n + 1 := by
  have hle : r <= r * n := by
    calc
      r = r * 1 := (Nat.mul_one r).symm
      _ <= r * n := Nat.mul_le_mul_left r (by omega)
  omega

/-- 13. Consecutive coprimality for M_r(K_n): gcd(n - 1, n) = 1. -/
theorem mycielskian_clique_coprime (n : Nat) (hn : 1 <= n) :
    Nat.gcd (n - 1) n = 1 := by
  have h : n = (n - 1) + 1 := by omega
  rw [h, Nat.gcd_comm]
  have h2 := coprime_ak_plus_one_k 1 (n - 1)
  rw [Nat.one_mul] at h2
  exact h2

/-- 14. Divisibility chain for M_r(K_n): (n - 1) | n * (n - 1). -/
theorem mycielskian_clique_div (n : Nat) :
    (n - 1) ∣ n * (n - 1) :=
  Nat.dvd_mul_left (n - 1) n

/-- 15. Generalized Mycielskian M_r(K_{p,q}) multiplicity sum (p + q >= 2):
    2*r + 1 + r*(p + q - 2) = r*(p + q) + 1. -/
theorem mycielskian_bip_mult (p q r : Nat) (hpq : 2 <= p + q) :
    2 * r + 1 + r * (p + q - 2) = r * (p + q) + 1 := by
  have h1 : 2 * r + r * (p + q - 2) = r * (p + q) := by
    calc
      2 * r + r * (p + q - 2) = r * 2 + r * (p + q - 2) := by rw [Nat.mul_comm 2 r]
      _ = r * (2 + (p + q - 2)) := by rw [← Nat.mul_add]
      _ = r * (p + q) := by
          have : 2 + (p + q - 2) = p + q := by omega
          rw [this]
  omega

/-- 16. Non-bipartite R-graph 2x2 core determinant identity: det [[2m, 2], [2, 0]] = -4. -/
theorem rgraph_nonbip_core_det (m : Int) :
    (2 * m) * 0 - 2 * 2 = -4 := by
  simp

end RGraphMycielskianSNFCore

#print axioms RGraphMycielskianSNFCore.coprime_ak_plus_one_k
#print axioms RGraphMycielskianSNFCore.coupling_dim_le
#print axioms RGraphMycielskianSNFCore.coupling_dim_ge
#print axioms RGraphMycielskianSNFCore.rak_order_le
#print axioms RGraphMycielskianSNFCore.rak_order_ge
#print axioms RGraphMycielskianSNFCore.rak_div_le
#print axioms RGraphMycielskianSNFCore.rak_div_ge
#print axioms RGraphMycielskianSNFCore.rak_scale_div
#print axioms RGraphMycielskianSNFCore.rgraph_adj_bip_order
#print axioms RGraphMycielskianSNFCore.rgraph_adj_nonbip_order
#print axioms RGraphMycielskianSNFCore.mycielskian_order
#print axioms RGraphMycielskianSNFCore.mycielskian_clique_mult
#print axioms RGraphMycielskianSNFCore.mycielskian_clique_coprime
#print axioms RGraphMycielskianSNFCore.mycielskian_clique_div
#print axioms RGraphMycielskianSNFCore.mycielskian_bip_mult
#print axioms RGraphMycielskianSNFCore.rgraph_nonbip_core_det
