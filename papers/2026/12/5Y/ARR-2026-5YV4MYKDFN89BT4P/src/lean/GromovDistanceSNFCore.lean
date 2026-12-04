/-
  GromovDistanceSNFCore.lean
  Standalone Mathlib-free Lean 4.36.0 constructive core for Frontier F123
  (ARR-2026-5YV4MYKDFN89BT4P):
  Universal Integral Gromov-Product Congruence for Distance Matrices of
  Weighted Block-Cut Graphs, Weighted Trees, Mixed Clique/Odd-Cycle Graphs,
  and Bipartite Cacti.

  Scope disclosure: proves 16 constructive scalar, algebraic, multiplicity,
  divisibility-chain, and exact-cancellation identities supporting
  Theorems 2.1-5.1 (strictly zero Classical.choice, zero sorryAx,
  zero Lean.ofReduceBool).
-/

namespace GromovDistanceSNFCore

/-- 1. Core Gromov-product off-block cancellation identity:
    (d(x,p(y)) + d(p(y),y)) - (d(p(x),p(y)) + d(p(y),y)) - d(x,p(y)) + d(p(x),p(y)) = 0. -/
theorem gromov_offblock_cancel (a b c : Int) :
    (a + c) - (b + c) - a + b = 0 := by
  omega

/-- 2. Root-row Gromov reduction identity: (d(v0, p(y)) + d(p(y), y)) - d(v0, p(y)) = d(p(y), y). -/
theorem gromov_root_row (a c : Int) :
    (a + c) - a = c := by
  omega

/-- 3. Even-cycle antipodal Gromov null-row identity:
    if d(x, i) + d(x, k+i) = k and d(x, 0) + d(x, k) = k, and d0i + d0ki = k,
    then Gromov(i, x) + Gromov(k+i, x) - Gromov(k, x) = 0. -/
theorem even_cycle_antipodal_cancel (dxi dxki dx0 dxk d0i d0ki k : Int)
    (h1 : dxi + dxki = k) (h2 : dx0 + dxk = k) (h3 : d0i + d0ki = k) :
    (dxi - d0i - dx0) + (dxki - d0ki - dx0) - (dxk - k - dx0) = 0 := by
  omega

/-- 4. Odd-cycle tridiagonal linear-system interior row identity:
    (t - 1) + 2*(k + 1 - t) + t = 2*k + 1 for 1 <= t <= k. -/
theorem odd_cycle_interior_odd (k t : Nat) (ht1 : 1 <= t) (htk : t <= k) :
    (t - 1) + 2 * (k + 1 - t) + t = 2 * k + 1 := by
  omega

/-- 5. Odd-cycle tridiagonal linear-system even row identity:
    (k + 1 - t) + 2*t + (k - t) = 2*k + 1 for t <= k. -/
theorem odd_cycle_interior_even (k t : Nat) (htk : t <= k) :
    (k + 1 - t) + 2 * t + (k - t) = 2 * k + 1 := by
  omega

/-- 6. Odd-cycle tridiagonal boundary row identities:
    2*k + 1 = 2*k + 1 (row 1) and 1 + 2*k = 2*k + 1 (row 2k). -/
theorem odd_cycle_boundary_sum (k : Nat) :
    1 + 2 * k = 2 * k + 1 := by
  omega

/-- 7. Odd-cycle paired sum identity: each pair (k + 1 - t) + t = k + 1,
    so k pairs sum to k*(k + 1). -/
theorem odd_cycle_pair_sum (k t : Nat) (htk : t <= k) :
    (k + 1 - t) + t = k + 1 := by
  omega

/-- 8. Weighted tree uniform multiplicity sum (n >= 3): 2 + (n - 3) + 1 = n. -/
theorem weighted_tree_mult_sum (n : Nat) (hn : 3 <= n) :
    2 + (n - 3) + 1 = n := by
  omega

/-- 9. Pairwise-coprime odd weighted tree multiplicity sum (m >= 3 edges, n = m + 1):
    2 + (m - 3) + 1 + 1 = m + 1. -/
theorem coprime_odd_tree_mult_sum (m : Nat) (hm : 3 <= m) :
    2 + (m - 3) + 1 + 1 = m + 1 := by
  omega

/-- 10. Pairwise-coprime odd weighted tree divisibility chain:
    if g | S and g | P, then (2 * g) | (2 * (S / g) * P) (in multiplicative form:
    write S = g * s0, P = g * p0 -> (2 * g) | (2 * s0 * (g * p0))). -/
theorem coprime_odd_tree_div (g s0 p0 : Nat) :
    (2 * g) ∣ (2 * s0 * (g * p0)) := by
  refine ⟨s0 * p0, ?_⟩
  calc
    2 * s0 * (g * p0) = (2 * s0 * g) * p0 := (Nat.mul_assoc (2 * s0) g p0).symm
    _ = (2 * (s0 * g)) * p0 := by rw [Nat.mul_assoc 2 s0 g]
    _ = (2 * (g * s0)) * p0 := by rw [Nat.mul_comm s0 g]
    _ = ((2 * g) * s0) * p0 := by rw [← Nat.mul_assoc 2 g s0]
    _ = (2 * g) * (s0 * p0) := Nat.mul_assoc (2 * g) s0 p0

/-- 11. Uniform clique block graph B(K_r^(b)) vertex-order multiplicity sum (r >= 2, b >= 2):
    (b*(r - 2) + 2) + (b - 2) + 1 = 1 + b*(r - 1). -/
theorem uniform_block_mult_sum (r b : Nat) (hr : 2 <= r) (hb : 2 <= b) :
    (b * (r - 2) + 2) + (b - 2) + 1 = 1 + b * (r - 1) := by
  have h1 : b * (r - 2) + b = b * (r - 1) := by
    calc
      b * (r - 2) + b = b * (r - 2) + b * 1 := by rw [Nat.mul_one]
      _ = b * ((r - 2) + 1) := by rw [← Nat.mul_add]
      _ = b * (r - 1) := by
          have : (r - 2) + 1 = r - 1 := by omega
          rw [this]
  omega

/-- 12. Uniform clique block graph divisibility: r | b * (r - 1) * r. -/
theorem uniform_block_div (r b : Nat) :
    r ∣ b * (r - 1) * r :=
  Nat.dvd_mul_left r (b * (r - 1))

/-- 13. Uniform odd-cycle cactus C(C_{2k+1}^(b)) vertex-order multiplicity sum (k >= 1, b >= 2):
    (b*(2k - 1) + 2) + (b - 2) + 1 = 1 + b*(2k). -/
theorem uniform_odd_cactus_mult_sum (k b : Nat) (hk : 1 <= k) (hb : 2 <= b) :
    (b * (2 * k - 1) + 2) + (b - 2) + 1 = 1 + b * (2 * k) := by
  have h1 : b * (2 * k - 1) + b = b * (2 * k) := by
    calc
      b * (2 * k - 1) + b = b * (2 * k - 1) + b * 1 := by rw [Nat.mul_one]
      _ = b * ((2 * k - 1) + 1) := by rw [← Nat.mul_add]
      _ = b * (2 * k) := by
          have : (2 * k - 1) + 1 = 2 * k := by omega
          rw [this]
  omega

/-- 14. Uniform odd-cycle cactus divisibility: (2k + 1) | b * k * (k + 1) * (2k + 1). -/
theorem uniform_odd_cactus_div (k b : Nat) :
    (2 * k + 1) ∣ b * k * (k + 1) * (2 * k + 1) :=
  Nat.dvd_mul_left (2 * k + 1) (b * k * (k + 1))

/-- 15. Bipartite (even-cycle & bridge) cactus order conservation:
    for b blocks of sizes 2*k_i with K = sum k_i >= 2 and N = 1 + sum(2*k_i - 1) = 1 + 2*K - b,
    nonzero count (1 + K) + nullity (K - b) = 1 + 2*K - b. -/
theorem bip_cactus_order_sum (K b : Nat) (hK : 2 <= K) (hb : b <= K) :
    (2 + (K - 2) + 1) + (K - b) = 1 + 2 * K - b := by
  omega

/-- 16. Bipartite cactus invariant-factor divisibility: 2 | (2 * K). -/
theorem bip_cactus_div (K : Nat) :
    2 ∣ 2 * K :=
  Nat.dvd_mul_right 2 K

end GromovDistanceSNFCore

#print axioms GromovDistanceSNFCore.gromov_offblock_cancel
#print axioms GromovDistanceSNFCore.gromov_root_row
#print axioms GromovDistanceSNFCore.even_cycle_antipodal_cancel
#print axioms GromovDistanceSNFCore.odd_cycle_interior_odd
#print axioms GromovDistanceSNFCore.odd_cycle_interior_even
#print axioms GromovDistanceSNFCore.odd_cycle_boundary_sum
#print axioms GromovDistanceSNFCore.odd_cycle_pair_sum
#print axioms GromovDistanceSNFCore.weighted_tree_mult_sum
#print axioms GromovDistanceSNFCore.coprime_odd_tree_mult_sum
#print axioms GromovDistanceSNFCore.coprime_odd_tree_div
#print axioms GromovDistanceSNFCore.uniform_block_mult_sum
#print axioms GromovDistanceSNFCore.uniform_block_div
#print axioms GromovDistanceSNFCore.uniform_odd_cactus_mult_sum
#print axioms GromovDistanceSNFCore.uniform_odd_cactus_div
#print axioms GromovDistanceSNFCore.bip_cactus_order_sum
#print axioms GromovDistanceSNFCore.bip_cactus_div
