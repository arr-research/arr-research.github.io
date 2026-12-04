/-
  DistanceMatrixSNFCore.lean
  Standalone Mathlib-free Lean 4.36.0 constructive Nat-arithmetic core for
  Frontier F109 (ARR-2026-1WKGFYXKXD8WFS93): Universal Integral Smith Normal
  Forms of Distance Matrices under Cartesian Products, Cut-Vertex Decompositions,
  and Cyclic-Gromov Arrowhead Reduction.

  Honest scope: certifies 20 scalar natural-number dimension, rank, coprimality,
  determinant-product, and divisibility invariants entering Theorems 2.1--4.1.
  Full matrix congruences and SNFs are proved analytically in paper.tex and
  checked exhaustively in zero-float exact Python (verify_f109_distance_matrix.py).
-/

namespace DistanceMatrixSNFCore

/-- 1. Wedge order identity for two pointed graphs on n1, n2 >= 1 vertices. -/
theorem wedge_order_add (n1 n2 : Nat) (h1 : n1 ≥ 1) (h2 : n2 ≥ 1) :
    1 + (n1 - 1) + (n2 - 1) = n1 + n2 - 1 := by
  omega

/-- 2. Exact Cartesian-product nullity split: n1*n2 = (n1+n2-1) + (n1-1)*(n2-1). -/
theorem cart_nullity_two (n1 n2 : Nat) (h1 : n1 ≥ 1) (h2 : n2 ≥ 1) :
    n1 * n2 = (n1 + n2 - 1) + (n1 - 1) * (n2 - 1) := by
  cases n1 with
  | zero => omega
  | succ a =>
    cases n2 with
    | zero => omega
    | succ b =>
      simp only [Nat.add_sub_cancel]
      have h : (a + 1) * (b + 1) = a * b + a + b + 1 := by
        rw [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
        omega
      omega

/-- 3. Hypercube Q_k core bound: 2^k >= k + 1 for all k >= 0. -/
theorem hypercube_core_le : ∀ k : Nat, k + 1 ≤ 2 ^ k
  | 0 => by decide
  | k + 1 => by
    have ih := hypercube_core_le k
    rw [Nat.pow_succ]
    omega

/-- 4. Total invariant-factor count in Theorem 3.1 equals n_eff for b >= 2. -/
theorem arrowhead_factor_count (n b : Nat) (hb : b ≥ 2) (hn : n ≥ b + 1) :
    (n - b + 1) + (b - 2) + 1 = n := by
  omega

/-- 5. Uniform Hamming / block graph unit-factor count: n = 1 + b*(q-1) => n - b + 1 = b*(q-2) + 2. -/
theorem uniform_block_unit_count (b q : Nat) (hq : q ≥ 2) :
    (1 + b * (q - 1)) - b + 1 = b * (q - 2) + 2 := by
  have h1 : b * (q - 1) = b * (q - 2) + b := by
    have hq2 : q - 1 = (q - 2) + 1 := by omega
    rw [hq2, Nat.mul_add, Nat.mul_one]
  omega

/-- 6. Even-cycle isometric path collapse rank split: 2*s = (s + 1) + (s - 1). -/
theorem even_cycle_rank_split (s : Nat) (hs : s ≥ 1) :
    2 * s = (s + 1) + (s - 1) := by
  omega

/-- 7. Even-cycle antipodal distance sum: j + (s - j) = s for j <= s. -/
theorem even_cycle_antipodal_sum (s j : Nat) (hj : j ≤ s) :
    j + (s - j) = s := by
  omega

/-- 8. Two-dimensional even torus core order <= total vertex count: s1 + s2 + 1 <= (2*s1)*(2*s2). -/
theorem even_torus_2d_bound (s1 s2 : Nat) (h1 : s1 ≥ 2) (h2 : s2 ≥ 2) :
    s1 + s2 + 1 ≤ (2 * s1) * (2 * s2) := by
  have ha : 2 * s1 ≥ 4 := by omega
  have hb : 2 * s2 ≥ 4 := by omega
  have hc : (2 * s1) * (2 * s2) ≥ 4 * s2 := Nat.mul_le_mul_right (2 * s2) (by omega : 2 * s1 ≥ 2) |> fun h => by omega
  have hd : (2 * s1) * (2 * s2) ≥ 4 * s1 := Nat.mul_le_mul_left (2 * s1) (by omega : 2 * s2 ≥ 2) |> fun h => by omega
  omega

/-- 9. Tree / even-torus SNF product matches Graham-Pollak determinant: 2^(m-2) * (2*m) = m * 2^(m-1). -/
theorem tree_det_product (m : Nat) (hm : m ≥ 2) :
    2 ^ (m - 2) * (2 * m) = m * 2 ^ (m - 1) := by
  have hpow : 2 ^ (m - 1) = 2 ^ (m - 2) * 2 := by
    have heq : m - 1 = (m - 2) + 1 := by omega
    rw [heq, Nat.pow_succ]
  rw [hpow]
  have h1 : 2 ^ (m - 2) * (2 * m) = 2 ^ (m - 2) * 2 * m := by
    rw [Nat.mul_assoc]
  rw [h1, Nat.mul_comm (2 ^ (m - 2) * 2) m]

/-- 10. Odd-cycle quadratic Bezout identity: 4 * (r * (r + 1)) + 1 = (2*r + 1)^2. -/
theorem odd_cycle_bezout_sq (r : Nat) :
    4 * (r * (r + 1)) + 1 = (2 * r + 1) * (2 * r + 1) := by
  have hL : 4 * (r * (r + 1)) = 4 * (r * r) + 4 * r := by
    rw [Nat.mul_add, Nat.mul_one, Nat.mul_add]
  have hR : (2 * r + 1) * (2 * r + 1) = 4 * (r * r) + 4 * r + 1 := by
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    have h1 : 2 * r * (2 * r) = 4 * (r * r) := by
      rw [Nat.mul_assoc 2 r (2 * r), Nat.mul_left_comm r 2 r, ← Nat.mul_assoc 2 2 (r * r)]
    omega
  omega

/-- 11. Odd-cycle determinant/cofactor coprimality: gcd(r*(r+1), 2*r+1) = 1. -/
theorem odd_cycle_det_cof_coprime (r : Nat) :
    Nat.gcd (r * (r + 1)) (2 * r + 1) = 1 := by
  have hdiv : Nat.gcd (r * (r + 1)) (2 * r + 1) ∣ 1 := by
    have hd1 : Nat.gcd (r * (r + 1)) (2 * r + 1) ∣ 4 * (r * (r + 1)) :=
      Nat.dvd_trans (Nat.gcd_dvd_left _ _) (Nat.dvd_mul_left _ 4)
    have hd2 : Nat.gcd (r * (r + 1)) (2 * r + 1) ∣ (2 * r + 1) * (2 * r + 1) :=
      Nat.dvd_trans (Nat.gcd_dvd_right _ _) (Nat.dvd_mul_right _ _)
    rw [← odd_cycle_bezout_sq r] at hd2
    exact (Nat.dvd_add_right hd1).mp hd2
  exact Nat.eq_one_of_dvd_one hdiv

/-- 12. Odd-cycle inverse modulus coprimality: gcd(4, 2*r+1) = 1. -/
theorem odd_cycle_four_coprime (r : Nat) :
    Nat.gcd 4 (2 * r + 1) = 1 := by
  have hdiv : Nat.gcd 4 (2 * r + 1) ∣ 1 := by
    have hd1 : Nat.gcd 4 (2 * r + 1) ∣ 4 * (r * (r + 1)) :=
      Nat.dvd_trans (Nat.gcd_dvd_left _ _) (Nat.dvd_mul_right 4 _)
    have hd2 : Nat.gcd 4 (2 * r + 1) ∣ (2 * r + 1) * (2 * r + 1) :=
      Nat.dvd_trans (Nat.gcd_dvd_right _ _) (Nat.dvd_mul_right _ _)
    rw [← odd_cycle_bezout_sq r] at hd2
    exact (Nat.dvd_add_right hd1).mp hd2
  exact Nat.eq_one_of_dvd_one hdiv

/-- 13. Odd-cycle Gromov inverse diagonal entry congruence: (4*r - 2) + 4 = 2*(2*r + 1). -/
theorem odd_cycle_inv_diag (r : Nat) (hr : r ≥ 1) :
    (4 * r - 2) + 4 = 2 * (2 * r + 1) := by
  omega

/-- 14. Odd-cycle Gromov inverse antipodal entry congruence: (2*r - 3) + 4 = 2*r + 1. -/
theorem odd_cycle_inv_antipodal (r : Nat) (hr : r ≥ 2) :
    (2 * r - 3) + 4 = 2 * r + 1 := by
  omega

/-- 15. Clique determinant/cofactor coprimality: gcd(m - 1, m) = 1 for all m >= 1. -/
theorem clique_det_cof_coprime (m : Nat) (hm : m ≥ 1) :
    Nat.gcd (m - 1) m = 1 := by
  cases m with
  | zero => omega
  | succ k =>
    simp only [Nat.add_sub_cancel]
    have hdiv : Nat.gcd k (k + 1) ∣ 1 := by
      have hd1 : Nat.gcd k (k + 1) ∣ k := Nat.gcd_dvd_left k (k + 1)
      have hd2 : Nat.gcd k (k + 1) ∣ k + 1 := Nat.gcd_dvd_right k (k + 1)
      exact (Nat.dvd_add_right hd1).mp hd2
    exact Nat.eq_one_of_dvd_one hdiv

/-- 16. Uniform block / Hamming graph SNF product equals determinant: q^(b-2) * (b*q*(q-1)) = b*(q-1)*q^(b-1). -/
theorem uniform_block_det_product (b q : Nat) (hb : b ≥ 2) :
    q ^ (b - 2) * (b * q * (q - 1)) = b * (q - 1) * q ^ (b - 1) := by
  have hpow : q ^ (b - 1) = q ^ (b - 2) * q := by
    have heq : b - 1 = (b - 2) + 1 := by omega
    rw [heq, Nat.pow_succ]
  rw [hpow]
  calc
    q ^ (b - 2) * (b * q * (q - 1))
      = q ^ (b - 2) * (q * (b * (q - 1))) := by
          rw [Nat.mul_right_comm b q (q - 1), Nat.mul_comm (b * (q - 1)) q]
    _ = (q ^ (b - 2) * q) * (b * (q - 1)) := by rw [Nat.mul_assoc]
    _ = b * (q - 1) * (q ^ (b - 2) * q) := by rw [Nat.mul_comm]

/-- 17. Uniform odd-cycle cactus / odd-torus SNF product equals determinant. -/
theorem uniform_odd_cycle_det_product (b r : Nat) (hb : b ≥ 2) :
    (2 * r + 1) ^ (b - 2) * (b * (r * (r + 1)) * (2 * r + 1)) =
      b * (r * (r + 1)) * (2 * r + 1) ^ (b - 1) := by
  have hpow : (2 * r + 1) ^ (b - 1) = (2 * r + 1) ^ (b - 2) * (2 * r + 1) := by
    have heq : b - 1 = (b - 2) + 1 := by omega
    rw [heq, Nat.pow_succ]
  rw [hpow]
  calc
    (2 * r + 1) ^ (b - 2) * (b * (r * (r + 1)) * (2 * r + 1))
      = (2 * r + 1) ^ (b - 2) * ((2 * r + 1) * (b * (r * (r + 1)))) := by
          rw [Nat.mul_comm (b * (r * (r + 1))) (2 * r + 1)]
    _ = ((2 * r + 1) ^ (b - 2) * (2 * r + 1)) * (b * (r * (r + 1))) := by rw [Nat.mul_assoc]
    _ = b * (r * (r + 1)) * ((2 * r + 1) ^ (b - 2) * (2 * r + 1)) := by rw [Nat.mul_comm]

/-- 18. Strict positivity of Graham-Hoffman-Hosoya two-block determinant sum. -/
theorem two_block_sum_pos (a1 c1 a2 c2 : Nat)
    (ha1 : a1 ≥ 1) (hc1 : c1 ≥ 1) (ha2 : a2 ≥ 1) (hc2 : c2 ≥ 1) :
    a1 * c2 + a2 * c1 ≥ 2 := by
  have h1 : a1 * c2 ≥ 1 := Nat.mul_pos ha1 hc2
  have h2 : a2 * c1 ≥ 1 := Nat.mul_pos ha2 hc1
  omega

/-- 19. Three-block divisibility: gcd(c1, gcd(c2, c3)) divides a1*c2*c3 + a2*c1*c3 + a3*c1*c2. -/
theorem three_block_d1_dvd_sum (a1 a2 a3 c1 c2 c3 : Nat) :
    Nat.gcd c1 (Nat.gcd c2 c3) ∣ (a1 * c2 * c3 + a2 * c1 * c3 + a3 * c1 * c2) := by
  let g := Nat.gcd c1 (Nat.gcd c2 c3)
  have hg1 : g ∣ c1 := Nat.gcd_dvd_left c1 (Nat.gcd c2 c3)
  have hg23 : g ∣ Nat.gcd c2 c3 := Nat.gcd_dvd_right c1 (Nat.gcd c2 c3)
  have hg2 : g ∣ c2 := Nat.dvd_trans hg23 (Nat.gcd_dvd_left c2 c3)
  have hterm1 : g ∣ a1 * c2 * c3 :=
    Nat.dvd_trans hg2 (Nat.dvd_trans (Nat.dvd_mul_left c2 a1) (Nat.dvd_mul_right (a1 * c2) c3))
  have hterm2 : g ∣ a2 * c1 * c3 :=
    Nat.dvd_trans hg1 (Nat.dvd_trans (Nat.dvd_mul_left c1 a2) (Nat.dvd_mul_right (a2 * c1) c3))
  have hterm3 : g ∣ a3 * c1 * c2 :=
    Nat.dvd_trans hg1 (Nat.dvd_trans (Nat.dvd_mul_left c1 a3) (Nat.dvd_mul_right (a3 * c1) c2))
  exact Nat.dvd_add (Nat.dvd_add hterm1 hterm2) hterm3

/-- 20. Three-block uniform divisibility chain: c^2 divides a1*c^2 + a2*c^2 + a3*c^2. -/
theorem three_block_uniform_sq_dvd (a1 a2 a3 c : Nat) :
    c * c ∣ (a1 * (c * c) + a2 * (c * c) + a3 * (c * c)) := by
  exact ⟨a1 + a2 + a3, by
    rw [Nat.mul_add, Nat.mul_add, Nat.mul_comm (c * c) a1, Nat.mul_comm (c * c) a2, Nat.mul_comm (c * c) a3]⟩

end DistanceMatrixSNFCore

#print axioms DistanceMatrixSNFCore.wedge_order_add
#print axioms DistanceMatrixSNFCore.cart_nullity_two
#print axioms DistanceMatrixSNFCore.hypercube_core_le
#print axioms DistanceMatrixSNFCore.arrowhead_factor_count
#print axioms DistanceMatrixSNFCore.uniform_block_unit_count
#print axioms DistanceMatrixSNFCore.even_cycle_rank_split
#print axioms DistanceMatrixSNFCore.even_cycle_antipodal_sum
#print axioms DistanceMatrixSNFCore.even_torus_2d_bound
#print axioms DistanceMatrixSNFCore.tree_det_product
#print axioms DistanceMatrixSNFCore.odd_cycle_bezout_sq
#print axioms DistanceMatrixSNFCore.odd_cycle_det_cof_coprime
#print axioms DistanceMatrixSNFCore.odd_cycle_four_coprime
#print axioms DistanceMatrixSNFCore.odd_cycle_inv_diag
#print axioms DistanceMatrixSNFCore.odd_cycle_inv_antipodal
#print axioms DistanceMatrixSNFCore.clique_det_cof_coprime
#print axioms DistanceMatrixSNFCore.uniform_block_det_product
#print axioms DistanceMatrixSNFCore.uniform_odd_cycle_det_product
#print axioms DistanceMatrixSNFCore.two_block_sum_pos
#print axioms DistanceMatrixSNFCore.three_block_d1_dvd_sum
#print axioms DistanceMatrixSNFCore.three_block_uniform_sq_dvd
