/-
  SubdivisionCycleGramSNFCore.lean
  Standalone Mathlib-free Lean 4.36.0 constructive core for Frontier F121
  (ARR-2026-7N8HJQ55F390EBV4):
  Universal Integral Smith Normal Forms of Graph Subdivision, Line-Graph, and
  Q-Graph Operators.

  Scope disclosure: proves 16 constructive scalar, dimension, multiplicity,
  divisibility-chain, and exact-scaling identities supporting Theorems 2.1-5.1
  (strictly zero Classical.choice, zero sorryAx, zero Lean.ofReduceBool).
-/

namespace SubdivisionCycleGramSNFCore

/-- 1. Cyclomatic number dimension identity: (n - 1) + (m - (n - 1)) = m for connected graphs (m >= n - 1). -/
theorem cyclomatic_dim_sum (n m : Nat) (h : n - 1 <= m) :
    (n - 1) + (m - (n - 1)) = m := by
  omega

/-- 2. Inhomogeneous k-subdivision vertex count identity:
    (n - 1) + sum(k_j - 1) = (sum(k_j - 2) + 2*(n - 1)) + (m - (n - 1)) when sum(k_j) >= 2*m. -/
theorem inhom_subdiv_unit_count (n m S : Nat) (hn : 1 <= n) (hm : n - 1 <= m) (hS : 2 * m <= S) :
    ((S - 2 * m) + 2 * (n - 1)) + (m - (n - 1)) + 1 = n + (S - m) := by
  omega

/-- 3. Uniform k-subdivision vertex count decomposition for k >= 2. -/
theorem uniform_subdiv_order (n m k : Nat) (hn : 1 <= n) (hm : n - 1 <= m) (hk : 2 <= k) :
    (m * (k - 2) + 2 * (n - 1)) + (m - (n - 1)) + 1 = n + m * (k - 1) := by
  have h1 : m * (k - 2) + m = m * (k - 1) := by
    have hk1 : k - 2 + 1 = k - 1 := by omega
    calc
      m * (k - 2) + m = m * (k - 2) + m * 1 := by rw [Nat.mul_one]
      _ = m * (k - 2 + 1) := by rw [← Nat.mul_add]
      _ = m * (k - 1) := by rw [hk1]
  omega

/-- 4. Uniform k-subdivision determinant scaling: (k * a) * (k * b) = k^2 * (a * b). -/
theorem subdiv_scale_pair (k a b : Nat) :
    (k * a) * (k * b) = (k * k) * (a * b) := by
  calc
    (k * a) * (k * b) = k * (a * (k * b)) := Nat.mul_assoc k a (k * b)
    _ = k * ((a * k) * b) := by rw [← Nat.mul_assoc a k b]
    _ = k * ((k * a) * b) := by rw [Nat.mul_comm a k]
    _ = k * (k * (a * b)) := by rw [Nat.mul_assoc k a b]
    _ = (k * k) * (a * b) := (Nat.mul_assoc k k (a * b)).symm

/-- 5. Divisibility preservation under uniform k-subdivision scaling. -/
theorem subdiv_div_chain (k d1 d2 : Nat) (h : d1 ∣ d2) :
    (k * d1) ∣ (k * d2) := by
  rcases h with ⟨q, hq⟩
  refine ⟨q, ?_⟩
  rw [hq, Nat.mul_assoc]

/-- 6. Subdivision adjacency rank + nullity identity (bipartite case): 2*(n - 1) + (m - n + 2) = n + m. -/
theorem subdiv_adj_bip_order (n m : Nat) (hn : 1 <= n) (hm : n - 1 <= m) :
    2 * (n - 1) + (m + 2 - n) = n + m := by
  omega

/-- 7. Subdivision adjacency rank + nullity identity (non-bipartite case, m >= n):
    2*(n - 1) + 2 + (m - n) = n + m. -/
theorem subdiv_adj_nonbip_order (n m : Nat) (hn : 1 <= n) (hm : n <= m) :
    2 * (n - 1) + 2 + (m - n) = n + m := by
  omega

/-- 8. Line-graph shifted adjacency A(L(G)) + 2I rank + nullity (bipartite case, n >= 2). -/
theorem line_shift_bip_order (n m : Nat) (hn : 2 <= n) (hm : n - 1 <= m) :
    (n - 2) + 1 + (m + 1 - n) = m := by
  omega

/-- 9. Line-graph shifted adjacency A(L(G)) + 2I rank + nullity (non-bipartite odd/even n >= 3). -/
theorem line_shift_nonbip_order (n m : Nat) (hn : 3 <= n) (hm : n <= m) :
    (n - 2) + 2 + (m - n) = m := by
  omega

/-- 10. Non-bipartite Q-graph determinant exponent conservation:
    (n - 1) + 1 + (m - n) = m, matching det = 2^(m - n) * det Q(G). -/
theorem qgraph_nonbip_exp (n m : Nat) (hn : 1 <= n) (hm : n <= m) :
    (n - 1) + 1 + (m - n) = m := by
  omega

/-- 11. Bipartite Q-graph / 2-subdivision order match: n + m = 2*(n - 1) + (m - (n - 1)) + 1. -/
theorem qgraph_bip_order (n m : Nat) (hn : 1 <= n) (hm : n - 1 <= m) :
    2 * (n - 1) + (m - (n - 1)) + 1 = n + m := by
  omega

/-- 12. Complete graph K_n cycle-space unit multiplicity:
    for n >= 3, c(K_n) = (n-2)(n-3)/2 + (n-2), proved in doubled form without division. -/
theorem clique_cycle_mult_doubled (n : Nat) (hn : 3 <= n) :
    (n - 2) * (n - 3) + 2 * (n - 2) = n * (n - 1) - 2 * (n - 1) := by
  have h1 : (n - 2) * (n - 3) + 2 * (n - 2) = (n - 2) * (n - 1) := by
    calc
      (n - 2) * (n - 3) + 2 * (n - 2)
          = (n - 2) * (n - 3) + (n - 2) * 2 := by rw [Nat.mul_comm 2 (n - 2)]
      _ = (n - 2) * ((n - 3) + 2) := by rw [← Nat.mul_add]
      _ = (n - 2) * (n - 1) := by
          have : (n - 3) + 2 = n - 1 := by omega
          rw [this]
  have h2 : n * (n - 1) - 2 * (n - 1) = (n - 2) * (n - 1) := by
    rw [← Nat.sub_mul]
  rw [h1, h2]

/-- 13. Complete bipartite K_{p,q} cycle-space unit multiplicity (2 <= p <= q):
    (p - 2)*(q - 2) + (p - 2) + (q - p) + (p - 2) + 1 = (p - 1)*(q - 1). -/
theorem bip_cycle_mult (p q : Nat) (hp : 2 <= p) (hpq : p <= q) :
    (p - 2) * (q - 2) + (p - 2) + (q - p) + (p - 2) + 1 = (p - 1) * (q - 1) := by
  have h1 : (p - 1) * (q - 1) = ((p - 2) + 1) * ((q - 2) + 1) := by
    have ha : p - 1 = (p - 2) + 1 := by omega
    have hb : q - 1 = (q - 2) + 1 := by omega
    rw [ha, hb]
  rw [h1, Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul]
  omega

/-- 14. Complete bipartite K_{p,q} invariant-factor divisibility chain:
    with g = gcd(p, q) and l = lcm(p, q), g | p, p | l, and l | (p * q). -/
theorem bip_div_chain (p q : Nat) :
    Nat.gcd p q ∣ p ∧ p ∣ Nat.lcm p q ∧ Nat.lcm p q ∣ p * q := by
  refine ⟨Nat.gcd_dvd_left p q, Nat.dvd_lcm_left p q, ?_⟩
  exact Nat.lcm_dvd (Nat.dvd_mul_right p q) (Nat.dvd_mul_left q p)

/-- 15. Complete bipartite K_{p,q} invariant-factor product identity:
    (gcd(p, q) * lcm(p, q)) = p * q. -/
theorem bip_gcd_lcm_prod (p q : Nat) :
    Nat.gcd p q * Nat.lcm p q = p * q :=
  Nat.gcd_mul_lcm p q

/-- 16. Scaled bipartite K_{p,q} divisibility chain for k-subdivisions and Q-graphs (k >= 1):
    k | k*g | k*p | k*l | k*(p*q). -/
theorem bip_scaled_div_chain (k p q : Nat) :
    k ∣ k * Nat.gcd p q ∧
    k * Nat.gcd p q ∣ k * p ∧
    k * p ∣ k * Nat.lcm p q ∧
    k * Nat.lcm p q ∣ k * (p * q) := by
  have h := bip_div_chain p q
  refine ⟨Nat.dvd_mul_right k (Nat.gcd p q), ?_, ?_, ?_⟩
  · exact subdiv_div_chain k (Nat.gcd p q) p h.1
  · exact subdiv_div_chain k p (Nat.lcm p q) h.2.1
  · exact subdiv_div_chain k (Nat.lcm p q) (p * q) h.2.2

end SubdivisionCycleGramSNFCore

#print axioms SubdivisionCycleGramSNFCore.cyclomatic_dim_sum
#print axioms SubdivisionCycleGramSNFCore.inhom_subdiv_unit_count
#print axioms SubdivisionCycleGramSNFCore.uniform_subdiv_order
#print axioms SubdivisionCycleGramSNFCore.subdiv_scale_pair
#print axioms SubdivisionCycleGramSNFCore.subdiv_div_chain
#print axioms SubdivisionCycleGramSNFCore.subdiv_adj_bip_order
#print axioms SubdivisionCycleGramSNFCore.subdiv_adj_nonbip_order
#print axioms SubdivisionCycleGramSNFCore.line_shift_bip_order
#print axioms SubdivisionCycleGramSNFCore.line_shift_nonbip_order
#print axioms SubdivisionCycleGramSNFCore.qgraph_nonbip_exp
#print axioms SubdivisionCycleGramSNFCore.qgraph_bip_order
#print axioms SubdivisionCycleGramSNFCore.clique_cycle_mult_doubled
#print axioms SubdivisionCycleGramSNFCore.bip_cycle_mult
#print axioms SubdivisionCycleGramSNFCore.bip_div_chain
#print axioms SubdivisionCycleGramSNFCore.bip_gcd_lcm_prod
#print axioms SubdivisionCycleGramSNFCore.bip_scaled_div_chain
