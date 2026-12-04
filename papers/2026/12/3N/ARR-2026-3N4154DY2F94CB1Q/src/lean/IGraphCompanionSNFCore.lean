/-!
F137 Lean 4.36.0 Constructive Core Kernel (Mathlib-free).
Proves 16 exact scalar, unit-spoke determinant, palindromic Laurent polynomial,
GP(n,2) cyclotomic residue, and degree-rank identities matching F137.
Honest boundary: formalizes these 16 scalar/algebraic identities over Int/Nat rather
than arbitrary 2n x 2n circulant/companion matrix SNF reductions over Z.
-/

namespace F137IGraphCompanionCore

-- 1. Unconditional unit-spoke elimination dimension balance: n + n = 2*n.
theorem unit_spoke_dim_balance (n : Nat) : n + n = 2 * n := by omega

-- 2. Companion matrix reduction rank balance for n >= j + k: (2n - 2*(j+k)) + 2*(j+k) = 2*n.
theorem companion_reduction_dim (n j k : Nat) (h : j + k <= n) :
    (2 * n - 2 * (j + k)) + 2 * (j + k) = 2 * n := by omega

-- 3. Normalized GP(n,2) Laplacian Chebyshev cubic evaluation: (3 - z)*(5 - z^2) - 1 = z^3 - 3*z^2 - 5*z + 14.
theorem gp_n2_laplacian_cubic (z : Int) :
    (3 - z) * (5 - z * z) - 1 = z * (z * z) - 3 * (z * z) - 5 * z + 14 := by
  have h1 : (3 - z) * (5 - z * z) = 3 * (5 - z * z) - z * (5 - z * z) := Int.sub_mul 3 z (5 - z * z)
  have h2 : 3 * (5 - z * z) = 15 - 3 * (z * z) := by rw [Int.mul_sub]; rfl
  have h3 : z * (5 - z * z) = 5 * z - z * (z * z) := by rw [Int.mul_sub, Int.mul_comm z 5]
  rw [h1, h2, h3]
  omega

-- 4. Exact root z = 2 factorization of GP(n,2) Laplacian cubic:
-- z^3 - 3*z^2 - 5*z + 14 = (z - 2) * (z^2 - z - 7).
theorem gp_n2_cubic_factor (z : Int) :
    (z - 2) * (z * z - z - 7) = z * (z * z) - 3 * (z * z) - 5 * z + 14 := by
  have h1 : (z - 2) * (z * z - z - 7) = z * (z * z - z - 7) - 2 * (z * z - z - 7) :=
    Int.sub_mul z 2 (z * z - z - 7)
  have h2 : z * (z * z - z - 7) = z * (z * z) - z * z - 7 * z := by
    rw [Int.mul_sub, Int.mul_sub, Int.mul_comm z 7]
  have h3 : 2 * (z * z - z - 7) = 2 * (z * z) - 2 * z - 14 := by
    rw [Int.mul_sub, Int.mul_sub]; rfl
  rw [h1, h2, h3]
  omega

-- 5. At Phi_4 (z = 0): z^2 - z - 7 = -7.
theorem gp_n2_phi4_residue : (0 : Int) * 0 - 0 - 7 = -7 := by omega

-- 6. At Phi_6 (z = 1): z^2 - z - 7 = -7 (explaining 7^2 collision in Jac(GP(12m, 2))).
theorem gp_n2_phi6_residue : (1 : Int) * 1 - 1 - 7 = -7 := by omega

-- 7. At Phi_3 (z = -1): z^2 - z - 7 = -5.
theorem gp_n2_phi3_residue : (-1 : Int) * (-1) - (-1) - 7 = -5 := by omega

-- 8. At Phi_2 (z = -2): z^2 - z - 7 = -1.
theorem gp_n2_phi2_residue : (-2 : Int) * (-2) - (-2) - 7 = -1 := by omega

-- 9. Universal cubic-to-Phi_10 algebraic difference identity (implies z^2 - z - 7 = -6 whenever z^2 - z - 1 = 0 in any ring).
theorem gp_n2_phi10_constant (z : Int) :
    (z * z - z - 7) - (z * z - z - 1) = -6 := by omega

-- 10. Normalized GP(n,2) Adjacency Chebyshev cubic: z*(z^2 - 2) - 1 = z^3 - 2*z - 1 = (z + 1)*(z^2 - z - 1).
theorem gp_n2_adj_cubic_factor (z : Int) :
    (z + 1) * (z * z - z - 1) = z * (z * z - 2) - 1 := by
  have h1 : (z + 1) * (z * z - z - 1) = z * (z * z - z - 1) + 1 * (z * z - z - 1) :=
    Int.add_mul z 1 (z * z - z - 1)
  have h2 : z * (z * z - z - 1) = z * (z * z) - z * z - z := by
    rw [Int.mul_sub, Int.mul_sub, Int.mul_one]
  have h3 : z * (z * z - 2) = z * (z * z) - 2 * z := by
    rw [Int.mul_sub, Int.mul_comm z 2]
  rw [h1, h2, h3, Int.one_mul]
  omega

-- 11. Normalized GP(n,2) Signless Laplacian Chebyshev cubic:
-- (3 + z)*(3 + (z^2 - 2)) - 1 = z^3 + 3*z^2 + z + 2 (evaluates to 4 at z = -2).
theorem gp_n2_signless_cubic (z : Int) :
    (3 + z) * (3 + (z * z - 2)) - 1 = z * (z * z) + 3 * (z * z) + z + 2 := by
  have h1 : 3 + (z * z - 2) = z * z + 1 := by omega
  have h2 : (3 + z) * (z * z + 1) = 3 * (z * z + 1) + z * (z * z + 1) := Int.add_mul 3 z (z * z + 1)
  have h3 : 3 * (z * z + 1) = 3 * (z * z) + 3 := by rw [Int.mul_add]; rfl
  have h4 : z * (z * z + 1) = z * (z * z) + z := by rw [Int.mul_add, Int.mul_one]
  rw [h1, h2, h3, h4]
  omega

-- 12. 3-regular handshake identity for I(n, j, k): |V| = 2*n, |E| = 3*n, sum degrees = 6*n.
theorem igraph_cubic_handshake (n : Nat) : 2 * (3 * n) = (2 * n) * 3 := by omega

-- 13. Schur 2x2 unit-pivot block determinant identity: det [[a, 1], [1, b]] = a*b - 1.
theorem unit_spoke_2x2_det (a b : Int) : a * b - 1 * 1 = a * b - 1 := by omega

-- 14. Universal algebraic identity for Phi_5 norm 5 (implies (z+3)*(2-z) = 5 whenever z^2 + z - 1 = 0 in any ring).
theorem phi5_norm_five (z : Int) :
    (z + 3) * (2 - z) + (z * z + z - 1) = 5 := by
  have h1 : (z + 3) * (2 - z) = 6 - z - z * z := by
    rw [Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm z 2]
    omega
  rw [h1]
  omega

-- 15. General I(n, j, k) symbol degree: 2*(j + k) splits evenly around the midpoint j + k.
theorem palindromic_symbol_degree (j k : Nat) :
    (j + k) + (j + k) = 2 * (j + k) := by omega

-- 16. Palindromic Schur constant-term unit check: (-1) * (-1) = 1.
theorem monic_reciprocal_const_term : (-1 : Int) * (-1 : Int) = 1 := by omega

end F137IGraphCompanionCore
