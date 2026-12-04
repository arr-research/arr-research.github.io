/-!
F129 Lean 4.36.0 Constructive Core Kernel (Mathlib-free).
Proves 16 exact scalar arithmetic, dimension bookkeeping, multipartite edge/degree,
Sylvester determinant-order balance, and rank/cone/line-graph identities matching
F129 over Z and Z_(p). Honest boundary: formalizes these 16 scalar/dimension/arithmetic
identities rather than general Z-module Smith normal form classification.
-/

namespace F129LineJoinMultipartiteCore

-- 1. Unbalanced multipartite adjacency SNF dimension balance: (a-1) + 1 + (n-a) = n.
theorem multipartite_adj_dim (n a : Nat) (ha1 : 1 <= a) (han : a <= n) :
    (a - 1) + 1 + (n - a) = n := by omega

-- 2. Multipartite core size matches false-twin decoupling when m >= 2: (m - 2) + 2 = m.
theorem multipartite_false_twin_dim (m : Nat) (hm : 2 <= m) :
    (m - 2) + 2 = m := by omega

-- 3. Regular graph handshake identity bounds edge count: 2 * m = n * k => n <= m when k >= 2.
theorem regular_handshake_edges (n k m : Nat) (h : 2 * m = n * k) (hk : 2 <= k) :
    n <= m := by
  have h1 : n * 2 <= n * k := Nat.mul_le_mul_left n hk
  have h2 : 2 * n = n * 2 := Nat.mul_comm 2 n
  omega

-- 4. Unbalanced multipartite 2x2 aux-core Schur determinant identity: d*(m*d) - (-(m-1)*d)*(-d) = d*d.
theorem multipartite_aux_pivot_det (d m : Int) :
    d * (m * d) - (-(m - 1) * d) * (-d) = d * d := by
  have h1 : d * (m * d) = m * (d * d) := by
    rw [← Int.mul_assoc, Int.mul_comm d m, Int.mul_assoc]
  have h2 : (-(m - 1) * d) * (-d) = (m - 1) * (d * d) := by
    have ha : -(m - 1) * d = -((m - 1) * d) := Int.neg_mul (m - 1) d
    rw [ha, Int.neg_mul_neg, Int.mul_assoc]
  have h3 : (m - 1) * (d * d) = m * (d * d) - d * d := by
    rw [Int.sub_mul, Int.one_mul]
  rw [h1, h2, h3]
  omega

-- 5. Line-graph nullity deficit for connected/general graphs with m >= n: (m - n) + n = m.
theorem line_nullity_split (n m : Nat) (h : n <= m) :
    (m - n) + n = m := Nat.sub_add_cancel h

-- 6. r-Cone ambient order matches true-twin shelf + (n+2) core: (r - 2) + (n + 2) = n + r.
theorem cone_core_dim (n r : Nat) (hr : 2 <= r) :
    (r - 2) + (n + 2) = n + r := by omega

-- 7. Arbitrary join G_1 v G_2 exact edge-degree handshake conservation.
theorem join_edge_handshake (n1 n2 m1 m2 : Nat) :
    (2 * m1 + n1 * n2) + (2 * m2 + n1 * n2) = 2 * (m1 + m2 + n1 * n2) := by
  omega

-- 8. False-twin diagonal degree complement: n = m_i + d_i where d_i = n - m_i.
theorem part_degree_complement (n m : Nat) (hm : m <= n) :
    m + (n - m) = n := by omega

-- 9. Exact 2-tuple coprime SNF conservation (gcd * lcm = a * b).
theorem gcd_lcm_product (a b : Nat) : Nat.gcd a b * Nat.lcm a b = a * b :=
  Nat.gcd_mul_lcm a b

-- 10. Signless vs Laplacian true-twin K_r cone parameter gap: (n+r) - (n+r-2) = 2.
theorem cone_LQ_gap (n r : Nat) (hr : 2 <= r) :
    (n + r) - (n + r - 2) = 2 := by omega

-- 11. Complete graph K_a line-graph order relation: a*(a-1) + a = a*a.
theorem triangular_line_order (a : Nat) (ha : 1 <= a) :
    a * (a - 1) + a = a * a := by
  calc
    a * (a - 1) + a = a * (a - 1) + a * 1 := by simp [Nat.mul_one]
    _ = a * (a - 1 + 1) := (Nat.mul_add a (a - 1) 1).symm
    _ = a * a := by rw [Nat.sub_add_cancel ha]

-- 12. r-Cone L-border identity: (n + r - 1)*r - (r - 1)*(n + r) = n.
theorem cone_L_border_eval (n r : Int) :
    (n + r - 1) * r - (r - 1) * (n + r) = n := by
  have h1 : (n + r - 1) * r = (n + r) * r - r := by rw [Int.sub_mul, Int.one_mul]
  have h2 : (r - 1) * (n + r) = r * (n + r) - (n + r) := by rw [Int.sub_mul, Int.one_mul]
  have hc : (n + r) * r = r * (n + r) := Int.mul_comm (n + r) r
  rw [h1, h2, hc]
  omega

-- 13. r-Cone Q-border identity: (n + r - 1)*r - (r - 1)*(n + r - 2) = n + 2*r - 2.
theorem cone_Q_border_eval (n r : Int) :
    (n + r - 1) * r - (r - 1) * (n + r - 2) = n + 2 * r - 2 := by
  have h1 : (n + r - 1) * r = r * (n + r - 1) := Int.mul_comm (n + r - 1) r
  have h2 : r * (n + r - 1) = r * n + r * r - r := by
    rw [Int.mul_sub, Int.mul_add, Int.mul_one]
  have h3 : (r - 1) * (n + r - 2) = r * (n + r - 2) - (n + r - 2) := by
    rw [Int.sub_mul, Int.one_mul]
  have h4 : r * (n + r - 2) = r * n + r * r - 2 * r := by
    rw [Int.mul_sub, Int.mul_add, Int.mul_comm r 2]
  rw [h1, h2, h3, h4]
  omega

-- 14. k-Regular line-graph degree shift relation: (2k - 2) - (-2) = 2k and (2k - 2) + (-2) = 2k - 4.
theorem line_regular_laplacian_shifts (k : Int) :
    ((2 * k - 2) - (-2) = 2 * k) ∧ ((2 * k - 2) + (-2) = 2 * k - 4) := by
  constructor <;> omega

-- 15. Kirchhoff spanning-tree degree balance: (a - 2) + (n - a) = n - 2 for a >= 2 and a <= n.
theorem kirchhoff_exponent_balance (n a : Nat) (ha : 2 <= a) (han : a <= n) :
    (a - 2) + (n - a) = n - 2 := by omega

-- 16. Exact 2x2 apex determinant of reduced Laplacian cone M_L(G, r):
-- (n + r - 1)*(r*(n + r)) - (-(r - 1)*(n + r))*(-(n + r)) = n*(n + r).
theorem cone_L_apex_det (n r : Int) :
    (n + r - 1) * (r * (n + r)) - (-(r - 1) * (n + r)) * (-(n + r)) = n * (n + r) := by
  have h1 : (n + r - 1) * (r * (n + r)) = ((n + r - 1) * r) * (n + r) := by
    rw [Int.mul_assoc]
  have h2 : (-(r - 1) * (n + r)) * (-(n + r)) = ((r - 1) * (n + r)) * (n + r) := by
    have ha : -(r - 1) * (n + r) = -((r - 1) * (n + r)) := Int.neg_mul (r - 1) (n + r)
    rw [ha, Int.neg_mul_neg]
  have h3 : ((n + r - 1) * r) * (n + r) - ((r - 1) * (n + r)) * (n + r) =
      ((n + r - 1) * r - (r - 1) * (n + r)) * (n + r) := (Int.sub_mul _ _ _).symm
  rw [h1, h2, h3, cone_L_border_eval n r]

end F129LineJoinMultipartiteCore
