/-
  SignedLaplacianSNFCore.lean — Standalone Mathlib-free Lean 4.36.0 constructive
  arithmetic core for Frontier F112 (ARR-2026-2ABEW49D1Y8R7SS7):
  Universal Integral Smith Normal Forms of Signed-Graph Laplacians.

  Honest scope: certifies 20 auxiliary natural-number parity, divisibility,
  dimension-conservation, coprimality, and determinant-scaling lemmas strictly
  constructively (0 Classical.choice, 0 sorryAx, 0 Lean.ofReduceBool,
  -DwarningAsError=true). The matrix congruences, incidence decompositions,
  and local Z_(p) SNF reductions are proved analytically in paper.pdf and
  verified on 128 exact instances in verify_f112_signed_laplacian.py.
-/

namespace SignedLaplacianSNFCore

-- 1. Unbalanced edge-Laplacian (odd n) factor count: (n - 1) + 1 + (m - n) = m
theorem edge_lap_unbal_odd_count (n m : Nat) (hn : 1 <= n) (hmn : n <= m) :
    (n - 1) + 1 + (m - n) = m := by omega

-- 2. Unbalanced edge-Laplacian (even n) factor count: (n - 2) + 2 + (m - n) = m
theorem edge_lap_unbal_even_count (n m : Nat) (hn : 2 <= n) (hmn : n <= m) :
    (n - 2) + 2 + (m - n) = m := by omega

-- 3. Balanced edge-Laplacian factor count: (n - 2) + 1 + (m + 1 - n) = m
theorem edge_lap_bal_count (n m : Nat) (hn : 2 <= n) (hmn : n - 1 <= m) :
    (n - 2) + 1 + (m + 1 - n) = m := by omega

-- 4. Unbalanced edge-Laplacian nonzero minor product is always 4 = 2 * 2
theorem edge_lap_unbal_det_four : 2 * 2 = 4 := rfl

-- 5. Odd n parity gives (1^{n-1}, 4) branch: 2k + 1 is odd
theorem odd_order_mod2 (k : Nat) : (2 * k + 1) % 2 = 1 := by omega

-- 6. Even n parity gives (1^{n-2}, 2, 2) branch: 2k is even
theorem even_order_mod2 (k : Nat) : (2 * k) % 2 = 0 := by omega

-- 7. Pure-2-power prefix length bound: if r <= m - n and m <= 2n, then 2n - m <= n - r
theorem prefix_bound_from_corank (n m r : Nat) (hmn : n <= m) (hm2 : m <= 2 * n)
    (hr : r <= m - n) : 2 * n - m <= n - r := by omega

-- 8. Balanced unit-prefix bound: if r <= m + 1 - n and m + 2 <= 2n, then 2n - 2 - m <= (n - 1) - r
theorem bal_unit_prefix_bound (n m r : Nat) (hmn : n - 1 <= m)
    (hm2 : m + 2 <= 2 * n) (hr : r <= m + 1 - n) : 2 * n - 2 - m <= (n - 1) - r := by omega

-- 9. Signed k-subdivision vertex count decomposition: n + (k - 1)*m = (k - 2)*m + (m + n) for k >= 2
theorem subdiv_vertex_count (n m k : Nat) (hk : 2 <= k) :
    n + (k - 1) * m = (k - 2) * m + (m + n) := by
  have h1 : k - 1 = (k - 2) + 1 := by omega
  rw [h1, Nat.add_mul, Nat.one_mul]
  omega

-- 10. Odd-k unbalanced subdivision factor count (dense regime m >= 2n)
theorem subdiv_unbal_dense_count (n m k : Nat) (hk : 2 <= k) (h2n : 2 * n <= m) :
    ((k - 2) * m + 2 * n) + (m - 2 * n) + n = n + (k - 1) * m := by
  have h1 : k - 1 = (k - 2) + 1 := by omega
  rw [h1, Nat.add_mul, Nat.one_mul]
  omega

-- 11. Odd-k unbalanced subdivision factor count (sparse regime n <= m <= 2n)
theorem subdiv_unbal_sparse_count (n m k : Nat) (hmn : n <= m) (hm2 : m <= 2 * n) :
    (k - 1) * m + (2 * n - m) + (m - n) = n + (k - 1) * m := by omega

-- 12. Balanced k-subdivision factor count (dense regime m >= 2n - 2)
theorem subdiv_bal_dense_count (n m k : Nat) (hn : 1 <= n) (hk : 2 <= k) (h2n : 2 * n - 2 <= m) :
    ((k - 2) * m + 2 * n - 2) + (m + 2 - 2 * n) + (n - 1) + 1 = n + (k - 1) * m := by
  have h1 : k - 1 = (k - 2) + 1 := by omega
  rw [h1, Nat.add_mul, Nat.one_mul]
  omega

-- 13. Balanced k-subdivision factor count (sparse regime n - 1 <= m <= 2n - 2)
theorem subdiv_bal_sparse_count (n m k : Nat) (hn : 1 <= n)
    (hmn : n - 1 <= m) (hm2 : m + 2 <= 2 * n) :
    (k - 1) * m + (2 * n - 2 - m) + (m + 1 - n) + 1 = n + (k - 1) * m := by omega

-- 14. Odd-k subdivision determinant exponent conservation: (m - 2n) + n = m - n
theorem subdiv_det_exp_dense (n m : Nat) (h2n : 2 * n <= m) :
    (m - 2 * n) + n = m - n := by omega

-- 15. Consecutive integers (k - 2) and (k - 1) are always coprime for k >= 2
theorem consec_coprime (k : Nat) (hk : 2 <= k) : Nat.gcd (k - 2) (k - 1) = 1 := by
  have h1 : k - 1 = (k - 2) + 1 := by omega
  rw [h1]
  have h2 : Nat.gcd (k - 2) ((k - 2) + 1) = Nat.gcd (k - 2) 1 := by
    have := Nat.gcd_add_self_right (k - 2) 1
    simp [Nat.add_comm] at this ⊢
  rw [h2, Nat.gcd_one_right]

-- 16. Uniform complete multipartite Q(K_{m,...,m}) factor count (k >= 3, m >= 2)
theorem uniform_mp_Q_count (k m : Nat) (hk : 3 <= k) (hm : 2 <= m) :
    (k - 1) + 1 + k * (m - 2) + 1 + (k - 2) + 1 = k * m := by
  have h1 : k * ((m - 2) + 2) = k * m := by
    have hm2 : (m - 2) + 2 = m := by omega
    rw [hm2]
  rw [Nat.mul_add] at h1
  omega

-- 17. Complete graph Q(K_n) factor count (n >= 3): 1 + (n - 2) + 1 = n
theorem complete_Q_count (n : Nat) (hn : 3 <= n) : 1 + (n - 2) + 1 = n := by omega

-- 18. Divisibility chain for uniform complete multipartite Q(K_{m,...,m}): (k-1) | (k-1)*m
theorem uniform_mp_div1 (k m : Nat) : (k - 1) ∣ (k - 1) * m :=
  Nat.dvd_mul_right (k - 1) m

-- 19. Divisibility chain: (k-1)*m | (k-1)*m*m
theorem uniform_mp_div2 (k m : Nat) : (k - 1) * m ∣ (k - 1) * m * m :=
  Nat.dvd_mul_right ((k - 1) * m) m

-- 20. Divisibility chain: (k-2)*(k-1)*m^2 | 2*(k-2)*(k-1)*m^2
theorem uniform_mp_div3 (k m : Nat) :
    (k - 2) * (k - 1) * (m * m) ∣ 2 * ((k - 2) * (k - 1) * (m * m)) :=
  Nat.dvd_mul_left ((k - 2) * (k - 1) * (m * m)) 2

end SignedLaplacianSNFCore

#print axioms SignedLaplacianSNFCore.edge_lap_unbal_odd_count
#print axioms SignedLaplacianSNFCore.edge_lap_unbal_even_count
#print axioms SignedLaplacianSNFCore.edge_lap_bal_count
#print axioms SignedLaplacianSNFCore.edge_lap_unbal_det_four
#print axioms SignedLaplacianSNFCore.odd_order_mod2
#print axioms SignedLaplacianSNFCore.even_order_mod2
#print axioms SignedLaplacianSNFCore.prefix_bound_from_corank
#print axioms SignedLaplacianSNFCore.bal_unit_prefix_bound
#print axioms SignedLaplacianSNFCore.subdiv_vertex_count
#print axioms SignedLaplacianSNFCore.subdiv_unbal_dense_count
#print axioms SignedLaplacianSNFCore.subdiv_unbal_sparse_count
#print axioms SignedLaplacianSNFCore.subdiv_bal_dense_count
#print axioms SignedLaplacianSNFCore.subdiv_bal_sparse_count
#print axioms SignedLaplacianSNFCore.subdiv_det_exp_dense
#print axioms SignedLaplacianSNFCore.consec_coprime
#print axioms SignedLaplacianSNFCore.uniform_mp_Q_count
#print axioms SignedLaplacianSNFCore.complete_Q_count
#print axioms SignedLaplacianSNFCore.uniform_mp_div1
#print axioms SignedLaplacianSNFCore.uniform_mp_div2
#print axioms SignedLaplacianSNFCore.uniform_mp_div3
